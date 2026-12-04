from pathlib import Path
import asyncio
import json
import math

from PIL import Image, ImageDraw
from playwright.async_api import async_playwright

B=Path(__file__).resolve().parent
Q=B/"qa"
path=B/"exports/iPhone-30-trieu-Apple-loi-bao-nhieu-08m50.mp4"
player=Q/"phone-player.html"
player.write_text(f"""<!doctype html><meta charset=utf-8>
<style>body{{margin:0;background:#102839}}video{{width:360px;height:202.5px;display:block}}</style>
<video muted playsinline preload="auto" src="{path.as_uri()}"></video>""","utf8")
chrome=next((Path.home()/".cache/puppeteer/chrome-headless-shell").glob(
    "win64-*/chrome-headless-shell-win64/chrome-headless-shell.exe"))
timing=json.loads((B/"timeline.json").read_text("utf8"))
windows=[dict(clip,id=scene["id"],first=scene["start"]+clip["at"])
    for scene in timing["scenes"] for clip in scene["inserts"]]

async def review(browser, windows):
    page=await browser.new_page(viewport={"width":360,"height":204},device_scale_factor=1)
    await page.goto(player.as_uri(),wait_until="domcontentloaded")
    await page.wait_for_function("document.querySelector('video').readyState >= 1")
    records=[]
    for clip in windows:
        start=clip["first"]/30
        end=start+clip["frames"]/30
        await page.evaluate("""async ({start,end}) => {
          const v=document.querySelector('video');
          v.pause();
          const seek = new Promise(done => v.addEventListener('seeked',done,{once:true}));
          v.currentTime=start+0.004;
          await seek;
          window.played=[];
          function record(now, meta) {
            played.push(meta.mediaTime);
            if (meta.mediaTime < end-.022) v.requestVideoFrameCallback(record);
            else v.pause();
          }
          v.requestVideoFrameCallback(record);
          await v.play();
        }""",{"start":start,"end":end})
        stills=[]
        for j,ratio in enumerate((.18,.51,.85)):
            await page.wait_for_function("t => played.at(-1) >= t",arg=start+ratio*(end-start))
            p=Q/f"play-{clip['file'].split('.')[0]}-{j}.jpg"
            await page.screenshot(path=str(p),type="jpeg",quality=90)
            stills.append(p.name)
        await page.wait_for_function("document.querySelector('video').paused")
        frames=await page.evaluate("played")
        assert frames[-1] >= end-.027 and frames[0] < start+.15 and len(frames) >= clip["frames"]*.66,(clip,frames[:5],len(frames))
        data=dict(scene=clip["id"],file=clip["file"],planned=clip["frames"],presented=len(frames),first=frames[0],last=frames[-1],stills=stills)
        records.append(data)
        print("Played at 360px",clip["file"],len(frames),flush=True)
    await page.close()
    return records

async def main():
    async with async_playwright() as pw:
        browser=await pw.chromium.launch(executable_path=str(chrome),headless=True)
        all_records=await asyncio.gather(*(review(browser,windows[i::3]) for i in range(3)))
        await browser.close()
    records=sorted([r for block in all_records for r in block],key=lambda r:r["first"])
    for k in range(0,len(records),6):
        subset=records[k:k+6]
        output=Image.new("RGB",(1080,len(subset)*227),"#152c40")
        draw=ImageDraw.Draw(output)
        for i,r in enumerate(subset):
            for j,fn in enumerate(r["stills"]):
                with Image.open(Q/fn) as source:
                    output.paste(source,(j*360,i*227))
                draw.text((j*360+7,i*227+205),f"{r['file']}  {r['first']:.2f}s",fill="white")
        output.save(Q/f"phone-playback-{k//6+1}.jpg",quality=95)
    (Q/"phone-playback.json").write_text(json.dumps(records,ensure_ascii=False,indent=2),"utf8")

if __name__=="__main__":
    asyncio.run(main())

