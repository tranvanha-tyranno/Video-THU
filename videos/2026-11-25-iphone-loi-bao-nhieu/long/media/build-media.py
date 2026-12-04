from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
import json
import subprocess
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
REVIEW = ROOT / "review"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
LICENSE = "https://www.pexels.com/license/"
CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"
cut_notes = REVIEW / "cut-notes.psv"
clip_list = []
for row in cut_notes.read_text(encoding="utf-8-sig").splitlines():
    if not row.strip():
        continue
    clip_id, start, duration, role, author, source, action, marks, space, overlay = row.split("|")
    video = json.loads((REVIEW / f"{clip_id}.json").read_text(encoding="utf-8"))
    start, duration = Decimal(start), Decimal(duration)
    frames = duration * 30
    assert frames == round(frames)
    assert start >= 0 and start + duration < Decimal(str(video["duration"]))
    assert video["width"] / video["height"] >= 16 / 9 - 0.01
    assert (ROOT / video["file"]).is_file()
    needs_treatment = clip_id in {"14377147", "4391434", "5075206", "5000003"}
    source_license = CC0 if clip_id in {"853987", "853794"} else LICENSE
    video.update(
        source_url=f"https://www.pexels.com/video/{source}-{clip_id}/",
        author=author,
        license="CC0 1.0" if source_license == CC0 else "Pexels License",
        license_url=source_license,
        role=role,
        in_sec=float(start),
        duration_sec=float(duration),
        out_sec=float(start+duration),
        frames_30fps=int(frames),
        action=action,
        brand_marks=marks,
        overlay_space=space,
        overlay_action=overlay,
        physical_location="Unverified. Use visible setting as illustrative context.",
        status="needs_brand_treatment" if needs_treatment else "candidate",
    )
    clip_list.append(video)

totals = {}
for clip in clip_list:
    entry = totals.setdefault(clip["status"], {"clips": 0, "frames_30fps": 0})
    entry["clips"] += 1
    entry["frames_30fps"] += clip["frames_30fps"]
for entry in totals.values():
    entry["seconds"] = round(entry["frames_30fps"] / 30, 3)

document = {
    "date": "2026-11-25",
    "usage": "Stock illustrations of the visible action. Use generic checkout, parcel and inventory shots only for broadly narrated operations. Keep Apple-specific store, sale, factory, price and financial statements separate from stock scenes.",
    "timing": "Source times in seconds, out-exclusive. Integer 30 fps frame counts are proposed edit lengths. Exact final 20% is a function of the rendered timeline.",
    "verification": "Complete source video decode through FFmpeg and sampled source-window image review. Five images sampled within each proposed range plus full-clip preview grids. Source selects are candidates for compositing. Screen, brand treatments and overlay sync need checking in the final picture.",
    "source_license": {
        "pexels": LICENSE,
        "cc0": CC0,
        "commercial_use": "https://help.pexels.com/hc/en-us/articles/360042295214-Can-I-use-the-photos-and-videos-for-a-commercial-project",
        "third_party_rights": "https://help.pexels.com/hc/en-us/articles/17635007931673-Do-I-need-certain-permissions-when-sharing-my-work",
    },
    "totals": totals,
    "clips": clip_list,
}
(ROOT / "media.json").write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def samples(clip):
    group = REVIEW / f'cut-{clip["id"]}'
    group.mkdir(exist_ok=True)
    times = [
        clip["in_sec"] + (clip["duration_sec"] - 0.12) * index / 4 + 0.04
        for index in range(5)
    ]
    image_paths = [group / f"{index}.jpg" for index in range(5)]
    for time, image_path in zip(times, image_paths):
        subprocess.run(
            [FFMPEG, "-nostdin", "-y", "-loglevel", "error", "-threads", "2",
             "-ss", f"{time:.4f}", "-i", str(ROOT / clip["file"]),
             "-an", "-vf", "scale=400:-2", "-frames:v", "1", "-q:v", "3",
             "-threads", "1", str(image_path)],
            check=True,
        )
    return times, image_paths

heading = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 29)
label = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 18)
small = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 15)

with ThreadPoolExecutor(max_workers=6) as pool:
    sampled = list(pool.map(samples, clip_list))

card_width = 390
card_height = 273
width = 3 * card_width + 30
height = ((len(clip_list) + 2) // 3) * card_height + 125
sheet = Image.new("RGB", (width, height), "#101722")
draw = ImageDraw.Draw(sheet)
draw.text((22, 20), "iPhone explainer footage candidates", font=heading, fill="#f2f6ff")
draw.text((23, 62), f"{len(clip_list)} horizontal clips     •     One representative source frame per candidate", font=small, fill="#c5d3e6")
draw.text((23, 88), "Blue labels identify iPhone imagery. Gold labels identify generic context. Pink labels require treatment.", font=small, fill="#c5d3e6")
for index, (clip, (times, paths)) in enumerate(zip(clip_list, sampled)):
    x = 22 + (index % 3) * card_width
    y = 125 + (index // 3) * card_height
    cover_idx = {"2825517":3,"853987":2,"16489012":2,"7362621":2,"6170330":3,"6754815":1,"5000003":3}.get(clip["id"],2)
    with Image.open(paths[cover_idx]) as preview:
        preview.thumbnail((366, 206))
        sheet.paste(preview, (x, y))
    color = "#ed9dbf" if clip["status"] != "candidate" else "#74cef9" if clip["role"].startswith("iPhone") else "#e9c574"
    draw.text((x, y+212), f'{clip["id"]}  {clip["role"]}', font=label, fill=color)
    draw.text((x, y+238), f'{clip["in_sec"]:.2f} to {clip["out_sec"]:.2f}s  •  {clip["duration_sec"]:.2f}s  •  {clip["author"]}', font=small, fill="#e3eaf4")
sheet.save(ROOT / "sheet.jpg", quality=92)

for start in range(0, len(clip_list), 5):
    batch = list(zip(clip_list, sampled))[start:start+5]
    strips = Image.new("RGB", (1500, 213*len(batch)), "#101722")
    draw = ImageDraw.Draw(strips)
    for row, (clip, (times, paths)) in enumerate(batch):
        y = row * 213
        draw.text((5, y+3), f'{clip["id"]} {clip["role"]}', font=label, fill="white")
        for column, (time, path) in enumerate(zip(times, paths)):
            x = column * 300
            with Image.open(path) as preview:
                preview.thumbnail((295, 167))
                strips.paste(preview, (x, y+25))
            draw.text((x+4, y+193), f"{time:.3f}s", font=small, fill="white")
    strips.save(REVIEW / f"selects-{start//5+1}.jpg", quality=89)
print(json.dumps(totals), flush=True)

