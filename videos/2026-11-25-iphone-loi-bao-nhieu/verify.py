from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess

import av
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw

B = Path(__file__).resolve().parent
Q = B / "qa"
F = imageio_ffmpeg.get_ffmpeg_exe()
V = B / "exports/iPhone-30-trieu-Apple-loi-bao-nhieu.mp4"
TIMING = json.loads((B / "timeline.json").read_text("utf8"))

def run(*args):
    return subprocess.run([F, "-hide_banner", "-y", *map(str, args)], check=True, capture_output=True)

def sample(path, vf, width, height):
    raw = run("-v", "error", "-i", path, "-map", "0:v:0", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1")
    return np.frombuffer(raw.stdout, dtype=np.uint8).reshape(-1, height, width, 3)

def sheet(data, indices, name, text=None, columns=3):
    h, w = data.shape[1:3]
    step = 23
    image = Image.new("RGB", (columns*w, ((len(indices)+columns-1)//columns)*(h+step)), "#10243a")
    draw = ImageDraw.Draw(image)
    for i, frame in enumerate(indices):
        x, y = (i%columns)*w, (i//columns)*(h+step)
        image.paste(Image.fromarray(data[frame]), (x,y))
        draw.text((x+4, y+h+3), f"{frame/30:05.2f}s" + ("  "+text[i] if text else ""), fill="white")
    image.save(Q / (name+".jpg"), quality=93)

def verify():
    run("-v", "error", "-i", B/"picture.mp4", "-i", B/"audio.m4a", "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", V)
    run("-v", "error", "-xerror", "-i", V, "-f", "null", "-")
    with av.open(V) as film:
        stream = film.streams.video[0]
        audio = film.streams.audio[0]
        assert stream.width == 1920 and stream.height == 1080 and stream.average_rate == 30
        assert stream.codec_context.name == "h264" and stream.format.name in {"yuv420p", "yuvj420p"}
        assert audio.codec_context.name == "aac" and audio.codec_context.sample_rate == 48000
        assert stream.frames == TIMING["frames"]
        duration = float(stream.duration * stream.time_base)

    frames = sample(V, "scale=360:202", 360, 202)
    assert len(frames) == TIMING["frames"]
    sources = []
    mask = np.zeros(len(frames), bool)
    matched = np.zeros(len(frames), bool)

    # Inspect a central region of each final frame against its own decoded footage source.
    # The tag, topic illustration and mascot sit outside this region.
    actual = sample(V, "crop=960:600:236:200,scale=64:40", 64, 40).astype(np.float32)
    cuts, names = [0], ["ident"]
    for scene in TIMING["scenes"]:
        s = scene["start"]
        if s:
            cuts.append(s)
            names.append(scene["id"])
        insert = scene["insert"]
        if not insert:
            continue
        a, n = s + insert["at"], insert["frames"]
        mask[a:a+n] = True
        prepared = B/"public/footage"/(scene["id"]+".mp4")
        # The video rectangle in the composition is x=132..1460, y=127.5..874.5.
        expected = sample(prepared, "scale=1328:746,crop=960:600:104:72,scale=64:40", 64, 40).astype(np.float32)
        assert len(expected) == n
        errors = np.abs(actual[a:a+n] - expected).mean(axis=(1,2,3))
        matched[a:a+n] = errors < 18
        assert matched[a:a+n].all(), (scene["id"], errors.max())
        for outside in [a+n]:
            assert np.abs(actual[outside] - expected[0 if outside<a else -1]).mean() > 14, (scene["id"], outside)
        cuts.extend((a, a+n))
        names.extend((scene["id"]+" footage in", scene["id"]+" footage out"))
        indices = np.linspace(a, a+n-1, 9, dtype=int)
        sheet(frames, indices, "export-footage-"+scene["id"])
        sources.append(dict(scene=scene["id"], first=a, frames=n, meanError=float(errors.mean()), maxError=float(errors.max()), **{k:insert[k] for k in ("url","source","sourceAt","sourceOut")}))
    assert mask.sum() == matched.sum() == TIMING["realFrames"] == len(frames)//5
    seam_indices = []
    seam_labels = []
    for frame, name in zip(cuts, names):
        times = [x for x in (frame-2, frame, frame+2) if x >= 0]
        seam_indices.extend(times)
        seam_labels.extend([name]*len(times))
    sheet(frames, seam_indices, "export-transitions")
    for i in range(0, len(frames), 30*25):
        idx = list(range(i, min(i+30*25,len(frames)), 30))
        sheet(frames, idx, f"export-overview-{i//750}", columns=5)
    run("-v", "error", "-i", V, "-frames:v", 1, Q/"export-frame-0000.png")

    sound = run("-nostats", "-i", V, "-af", "ebur128=peak=true", "-f", "null", "-").stderr.decode()
    lufs = float(re.findall(r"I:\s*([-\d.]+)\s+LUFS", sound)[-1])
    peak = float(re.findall(r"Peak:\s*([-\d.]+)\s+dBFS", sound)[-1])
    assert -17 <= lufs <= -15 and peak <= -4, (lufs, peak)
    srt = (V.parent / "iPhone-30-trieu.vi.srt").read_text("utf8")
    cues = re.findall(r"(\d\d):(\d\d):(\d\d),(\d\d\d)", srt)
    seconds = [int(h)*3600+int(m)*60+int(s)+int(ms)/1000 for h,m,s,ms in cues]
    assert seconds == sorted(seconds) and 0 < seconds[0] < seconds[-1] < duration
    report = dict(duration=duration, width=1920, height=1080, fps=30, codec="h264", audio="aac",
                  totalFrames=len(frames), footageFrames=int(mask.sum()), footagePercent=round(mask.mean()*100, 6),
                  LUFS=lufs, truePeak=peak, completeDecode=True, subtitleCues=len(seconds)//2,
                  footage=sources, sha256=hashlib.file_digest(V.open("rb"), "sha256").hexdigest())
    (Q/"verified.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), "utf8")
    archive = B.parents[0]/"_archive"/B.name
    archive.mkdir(parents=True, exist_ok=True)
    target = archive/V.name
    shutil.copy2(V, target)
    shutil.copy2(V.parent/"iPhone-30-trieu.vi.srt", archive/"iPhone-30-trieu.vi.srt")
    assert hashlib.file_digest(target.open("rb"),"sha256").hexdigest() == report["sha256"]
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    verify()



