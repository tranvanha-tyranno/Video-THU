from pathlib import Path
import json
import math
import shutil
import subprocess
import textwrap

import fitz
import imageio_ffmpeg
import numpy as np
from scipy.io import wavfile
from PIL import Image, ImageOps


BATCH = Path(__file__).resolve().parent
PUBLIC = BATCH / "public"
RATE = 48_000
FPS = 30
SAMPLES_PER_FRAME = RATE // FPS
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
END_POSES = {"hook":"11-point-right","vat":"06-idea","report":"11-point-right",
             "estimate":"16-confident","retail":"13-point-left","cost":"06-idea",
             "answer":"15-shrugging","ident":"12-waving","bye":"12-waving"}

# Source time and authorship are verified independently in originals/IPHONE-FOOTAGE-SOURCES.md.
CLIPS = {
    "hook": ("pexels-2825517-hd_1920_1080_24fps.mp4", .68, 4.60, 112, 0, "https://www.pexels.com/video/person-unboxing-a-red-iphone-2825517/"),
    "retail": ("pexels-853987-hd_1920_1080_25fps.mp4", 1.40, 8.90, 164, 0, "https://www.pexels.com/video/video-of-iphone-853987/"),
    "cost": ("pexels-16489012-uhd_3840_2160_24fps.mp4", 12.20, 16.32, 121, 0, "https://www.pexels.com/video/woman-using-and-iphone-16489012/"),
    "answer": ("pexels-16489012-uhd_3840_2160_24fps.mp4", 16.38, 19.70, None, 27, "https://www.pexels.com/video/woman-using-and-iphone-16489012/"),
}

def save_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), "utf8")

def run_ffmpeg(*args):
    subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", *map(str, args)], check=True)

def clock():
    takes = json.loads((BATCH / "takes.json").read_text("utf8"))
    scenes = []
    start = 0
    for scene in takes:
        key = scene["id"]
        offset = 9 if key != "ident" else 13
        beats = []
        for take in scene["takes"]:
            n = math.ceil(take["samples"] / SAMPLES_PER_FRAME)
            beats.append(dict(take, at=offset, frames=n))
            # Keep a reading hold under the recap before the last answer.
            offset += (max(178, n) if key == "answer" and len(beats) == 1 else n) + 8
        frames = offset + (44 if key == "bye" else 7)
        scenes.append(dict(id=key, setting=scene["setting"], start=start, frames=frames,
                           pose=scene["pose"], endPose=END_POSES[key], beats=beats, insert=None))
        start += frames

    scenes[-1]["frames"] += (-start) % 5
    total = sum(s["frames"] for s in scenes)
    target = total // 5
    for scene in scenes:
        key = scene["id"]
        if key not in CLIPS:
            continue
        file, source_at, source_out, window, delay, url = CLIPS[key]
        n = window if window is not None else target
        at = delay if key != "answer" else scene["beats"][0]["at"] + delay - 6
        assert 0 < n <= math.floor((source_out - source_at) * FPS), (key, n)
        assert at + n < scene["frames"]
        scene["insert"] = dict(at=at, frames=n, source=file, sourceAt=source_at,
                               sourceOut=source_at + n / FPS, url=url)
        target -= n
    assert target == 0 and sum(s["insert"]["frames"] for s in scenes if s["insert"]) * 5 == total
    timing = dict(fps=FPS, frames=total, realFrames=total // 5, scenes=scenes)
    save_json(BATCH / "timeline.json", timing)
    print("Frames", total, "footage", total // 5,
          [(s["id"], s["start"], s["frames"], s["insert"]["frames"] if s["insert"] else None) for s in scenes])
    return timing

def media(timing):
    out = PUBLIC / "footage"
    out.mkdir(exist_ok=True)
    for scene in timing["scenes"]:
        shot = scene["insert"]
        if shot is not None:
            run_ffmpeg("-ss", shot["sourceAt"], "-i", BATCH / "originals" / shot["source"],
                       "-vf", "fps=30,scale=1440:810,setsar=1", "-frames:v", shot["frames"],
                       "-an", "-c:v", "libx264", "-threads", 3, "-preset", "fast",
                       "-crf", 16, "-pix_fmt", "yuv420p", out / (scene["id"] + ".mp4"))
    with fitz.open(BATCH / "originals/apple-2026-10k.pdf") as doc:
        page = doc[29]
        assert "39.3%" in page.get_text() and "Gross margin percentage:" in page.get_text()
        page.get_pixmap(matrix=fitz.Matrix(3, 3), alpha=False).save(PUBLIC / "report.png")
    with Image.open(BATCH / "originals/pexels-photo-17500628.jpeg") as image:
        ImageOps.contain(ImageOps.exif_transpose(image), (900, 1400)).convert("RGB").save(PUBLIC / "iphone-photo.jpg", quality=93)

EFFECTS = {
    "tap": ("click/fs788933.ogg", "https://freesound.org/people/Mediasaur/sounds/788933/"),
    "slide": ("whoosh/fs830856.ogg", "https://freesound.org/people/MeanRaccoon/sounds/830856/"),
    "paper": ("whoosh/fs393811.ogg", "https://freesound.org/people/deleted_user_6479820/sounds/393811/"),
    "click": ("kit/click.ogg", "https://freesound.org/people/adh.dreaming/sounds/671105/"),
    "close": ("impact/fs745291.ogg", "https://freesound.org/people/SamsterBirdies/sounds/745291/"),
    "key": ("tick/fs528561.ogg", "https://freesound.org/people/Jummit/sounds/528561/"),
}

def audio(timing):
    track = np.zeros(timing["frames"] * SAMPLES_PER_FRAME, np.float32)
    narration = np.zeros_like(track)
    subtitles, effects = [], []


    def place(frame, samples, gain, action=None, source=None, line=None):
        off = frame * SAMPLES_PER_FRAME
        count = min(len(samples), len(track) - off)
        if count <= 0:
            return
        track[off:off+count] += gain * samples[:count]
        if action is not None:
            effects.append(dict(frame=frame, endSample=off+count, action=action, source=source,
                                gainDb=round(20*math.log10(gain), 2), line=line))

    library = Path.home() / ".codex/skills/sound-effects/sfx"
    cached = {}
    for key, (relative_path, _) in EFFECTS.items():
        src = library / relative_path
        path = BATCH / "audio-assets" / (key + ".ogg")
        if not path.exists():
            path.parent.mkdir(exist_ok=True)
            shutil.copy2(src, path)
        data = subprocess.check_output([FFMPEG, "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(RATE), "-f", "f32le", "pipe:1"])
        cached[key] = np.frombuffer(data, dtype=np.float32)

    def cue(scene, frame, key, gain, action, beat=0):
        source = dict(file="audio-assets/"+key+".ogg", url=EFFECTS[key][1], license="CC0")
        place(scene["start"] + frame, cached[key], gain, action, source, scene["beats"][beat]["caption"])

    def note(frame, freq, seconds, gain, name):
        t = np.arange(round(seconds * RATE)) / RATE
        wave = (np.sin(2*np.pi*freq*t)+.28*np.sin(4*np.pi*freq*t+.16)+.11*np.sin(6*np.pi*freq*t))
        wave *= (1 - np.exp(-85*t)) * np.exp(-2.6*t) * np.minimum(1, (t[-1]-t)/.12)
        place(frame, wave, gain, name, {"file":"prepare.py","license":"original"})

    def stamp(sample):
        ms = round(sample / 48)
        return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"

    for scene in timing["scenes"]:
        start = scene["start"]
        key = scene["id"]
        beats = scene["beats"]
        for beat in beats:
            sr, raw = wavfile.read(BATCH / "takes" / beat["file"])
            data = raw.astype(np.float32) / 32768
            assert sr == RATE and len(data) == beat["samples"]
            off = (start + beat["at"]) * SAMPLES_PER_FRAME
            narration[off:off+len(data)] = data
            lines = textwrap.wrap(beat["caption"], width=48, break_long_words=False)
            weights = [len(s) for s in lines]
            # Split long cues at text boundaries and keep them within the actual take.
            if len(lines) <= 2:
                subtitles.append((off, off+len(data), "\n".join(lines)))
            else:
                middle = len(data)*sum(weights[:2])//sum(weights)
                subtitles.extend([(off,off+middle,"\n".join(lines[:2])),
                                  (off+middle,off+len(data),"\n".join(lines[2:]))])
        first = beats[0]["at"]
        second = beats[1]["at"] if len(beats) > 1 else first
        if key == "ident":
            for d, hz, gain in [(0, 220, .056), (14, 329.63, .048), (32, 293.66, .040)]:
                note(start+d, hz, 2.0, gain, "Nhạc hiệu mở đầu theo bản Hòa Phát")
        elif key == "hook":
            cue(scene, 53, "slide", .047, "Tay nhấc điện thoại và thẻ giá trượt")
        elif key == "vat":
            for d in (14, 20, 27, 34):
                cue(scene, first+d, "key", .025, "Máy đẩy giấy")
            cue(scene, second+12, "paper", .070, "Tách dòng thuế trên hóa đơn", 1)
            cue(scene, second+53, "tap", .036, "Giá trước thuế hiện", 1)
        elif key == "report":
            cue(scene, first, "paper", .040, "Mở báo cáo")
            cue(scene, second+22, "click", .064, "Đóng khung ô Products 39,3%", 1)
        elif key == "estimate":
            cue(scene, first+22, "slide", .037, "Đưa giá vào sổ")
            cue(scene, second+14, "tap", .040, "Chia thanh giá trị", 1)
            note(start+second+72, 392, .67, .045, "Kết quả lãi gộp minh họa")
        elif key == "retail":
            cue(scene, 30, "tap", .038, "Đưa thẻ giá vào khung")
            cue(scene, second+46, "close", .044, "Điện thoại tới khay đại lý", 1)
        elif key == "cost":
            cue(scene, 23, "slide", .033, "Tách mô phỏng lớp linh kiện")
            for i, d in enumerate((49, 82, 105)):
                cue(scene, second+d, ["key", "tap", "click"][i], .040, "Đặt phiếu chi vào sổ", 1)
        elif key == "answer":
            cue(scene, scene["insert"]["at"]+11, "tap", .038, "Thẻ kết quả trượt vào cạnh điện thoại")
            cue(scene, second+28, "paper", .032, "Mở phần lãi từng chiếc", 1)
        else:
            for d, hz in [(14, 293.66), (30, 329.63), (48,220)]:
                note(start+d, hz, 2.0, .036, "Nhạc hiệu kết")
    for i, frame in enumerate(range(118, timing["frames"]-80, 65)):
        note(frame, [146.83, 196.00, 220.00, 164.81, 130.81, 146.83, 196.00, 164.81][i%8], 2.2, .0095, "Nhạc nền dây nhẹ")

    # Reduce the music and transients slightly under the speech by following its short-window energy.
    hop = 480
    windows = np.pad(narration, (0, (-len(narration)) % hop)).reshape(-1, hop)
    energy = np.sqrt(np.mean(windows**2, axis=1))
    active = np.interp(np.arange(len(narration)), np.arange(len(energy))*hop, np.clip(energy*14, 0, 1))
    track *= 1.0 - .32*active
    track += narration
    wavfile.write(BATCH / "voice-and-sound.wav", RATE, track)
    run_ffmpeg("-i", BATCH / "voice-and-sound.wav", "-af",
               "highpass=f=55,loudnorm=I=-16:TP=-5.5:LRA=8,aresample=48000,volume=2.4dB,alimiter=limit=0.55:level=false:latency=true",
               "-c:a", "aac", "-b:a", "192k", BATCH / "audio.m4a")
    (BATCH / "exports/iPhone-30-trieu.vi.srt").write_text(
        "\n".join(f"{i}\n{stamp(a)} --> {stamp(z)}\n{txt}\n" for i, (a,z,txt) in enumerate(subtitles, 1)), "utf8")
    save_json(BATCH / "qa/audio-cues.json", sorted(effects, key=lambda x: x["frame"]))

if __name__ == "__main__":
    timing = clock()
    media(timing)
    audio(timing)





