from pathlib import Path
import json

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

BATCH = Path(__file__).resolve().parent
QA = BATCH / "qa"
video = BATCH / "exports/iPhone-30-trieu-Apple-loi-bao-nhieu.mp4"
player = QA / "phone-player.html"
player.write_text(f"""<!doctype html><meta charset=utf-8>
<style>body{{margin:0;background:#102839}}video{{width:360px;height:202.5px;display:block}}</style>
<video muted playsinline preload="auto" src="{video.as_uri()}"></video>""", "utf8")
chrome = next((Path.home()/".cache/puppeteer/chrome-headless-shell").glob(
    "win64-*/chrome-headless-shell-win64/chrome-headless-shell.exe"))
timing = json.loads((BATCH/"timeline.json").read_text("utf8"))
footage = [scene for scene in timing["scenes"] if scene["insert"]]
rows, records = [], []
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=str(chrome), headless=True)
    page = browser.new_page(viewport={"width":360,"height":204}, device_scale_factor=1)
    page.goto(player.as_uri(), wait_until="domcontentloaded")
    page.wait_for_function("document.querySelector('video').readyState >= 1")
    for scene in footage:
        start = (scene["start"] + scene["insert"]["at"]) / 30
        end = start + scene["insert"]["frames"] / 30
        page.evaluate("""async ({start, end}) => {
            const v = document.querySelector('video');
            v.pause();
            v.currentTime = start + 0.004;
            await new Promise(resolve => v.addEventListener('seeked', resolve, {once: true}));
            window.playedFrames = [];
            function record(now, meta) {
                playedFrames.push({time:meta.mediaTime, frame:meta.presentedFrames});
                if (meta.mediaTime < end - 0.02) v.requestVideoFrameCallback(record);
                else v.pause();
            }
            v.requestVideoFrameCallback(record);
            await v.play();
        }""", {"start":start,"end":end})
        rendered = []
        for i, frac in enumerate([.18,.45,.75]):
            target = start + frac*(end-start)
            page.wait_for_function("t => playedFrames.at(-1)?.time >= t", arg=target)
            path = QA/f"phone-play-{scene['id']}-{i}.png"
            page.screenshot(path=str(path), animations="allow")
            rendered.append(path)
        page.wait_for_function("document.querySelector('video').paused")
        frames = page.evaluate("playedFrames")
        assert len(frames)>=(scene["insert"]["frames"] * .75), (scene["id"], len(frames))
        assert frames[-1]["time"] >= end - .025
        records.append({"id":scene["id"],"targetStart":start,"targetEnd":end,
                        "firstTime":frames[0]["time"],"lastTime":frames[-1]["time"],
                        "presentedCallbacks":len(frames),"phoneWidth":360})
        rows.append(rendered)
    browser.close()
dist=Image.new("RGB",(1080,len(rows)*226),'#102839')
draw=ImageDraw.Draw(dist)
for i, images in enumerate(rows):
    for j,file in enumerate(images):
        with Image.open(file) as frame:
            dist.paste(frame,(j*360,i*226))
        draw.text((j*360+5,i*226+205), file.stem, fill="white")
dist.save(QA/"phone-playback.jpg",quality=94)
(QA/"phone-playback.json").write_text(json.dumps(records,indent=2),"utf8")
print(json.dumps(records,indent=2))

