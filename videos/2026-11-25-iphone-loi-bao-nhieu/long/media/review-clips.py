import concurrent.futures
import json
from pathlib import Path
import re
import subprocess
import sys
import hashlib
import requests
from PIL import Image, ImageDraw
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
SCRATCH = Path("review")
SCRATCH.mkdir(exist_ok=True)
arguments = sys.argv[1:]
label = arguments.pop(0)

def inspect(asset_id):
    files = list(Path(".").glob(f"pexels-{asset_id}-*.mp4"))
    if files:
        file = files[0]
        url = f"https://videos.pexels.com/video-files/{asset_id}/{file.name.removeprefix('pexels-')}"
    else:
        with requests.get(f"https://www.pexels.com/download/video/{asset_id}/", timeout=(12, 25), stream=True) as response:
            response.raise_for_status()
            url = response.url
            if "video/" not in response.headers.get("content-type", ""):
                raise ValueError(f"unexpected download type {url}")
            file = Path(f"pexels-{Path(url.split('?')[0]).name}")
            temporary_file = file.with_suffix(".part")
            with temporary_file.open("wb") as output:
                for chunk in response.iter_content(1024*1024):
                    output.write(chunk)
            temporary_file.replace(file)
    metadata = subprocess.run([FF, "-hide_banner", "-i", str(file)], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True).stderr
    h, m, s = map(float,re.search(r"Duration: (\d+):(\d+):([\d.]+)", metadata).groups())
    duration = h*3600 + m*60 + s
    stream = next(line for line in metadata.splitlines() if "Video:" in line)
    width, height = map(int,re.search(r"(?<![\w])(\d{2,5})x(\d{2,5})(?![\w])",stream).groups())
    fps = re.search(r"([\d.]+) fps",stream).group(1)
    height_out = 160 if width / height >= 1.55 else 250
    step = min(2.5, duration / 7.6)
    prefix = SCRATCH / asset_id
    for frame in SCRATCH.glob(f"{asset_id}-*.jpg"):
        frame.unlink()
    cmd = [FF,"-nostdin","-v","error","-abort_on","empty_output","-xerror","-threads","2","-i",str(file),"-map","0:v:0","-vf",f"fps={1/step:.8f}:start_time=0:round=up,scale=-2:{height_out}","-q:v","3","-threads","1",f"{prefix}-%03d.jpg"]
    subprocess.run(cmd, check=True)
    with file.open("rb") as source:
        digest = hashlib.file_digest(source,"sha256").hexdigest()
    data = dict(id=asset_id,file=file.name,download_url=url,duration=duration,width=width,height=height,fps=float(fps),sha256=digest,step=step,full_decode=True)
    prefix.with_suffix(".json").write_text(json.dumps(data), encoding="utf-8")
    return data

rows = []
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    futures = {pool.submit(inspect, item): item for item in arguments}
    for future in concurrent.futures.as_completed(futures):
        try:
            rows.append(future.result())
            print({key: rows[-1][key] for key in ["id","duration","width","height","fps","file"]},flush=True)
        except Exception as error:
            print(futures[future], str(error),flush=True)
rows.sort(key=lambda row:arguments.index(row["id"]))
for group in range(0,len(rows), 6):
    selected=rows[group:group+6]
    sheet = Image.new("RGB",(1450, 196 * len(selected)), "#151b24")
    draw = ImageDraw.Draw(sheet)
    for y,row in enumerate(selected):
        top=196*y
        draw.text((8,top+3),f'{row["id"]} | {row["width"]}x{row["height"]} | {row["duration"]:.2f}s', fill="white")
        files = sorted(SCRATCH.glob(f'{row["id"]}-*.jpg'))
        for idx, file in enumerate(files[:8]):
            with Image.open(file) as frame:
                frame.thumbnail((178,150))
                x=idx*180
                sheet.paste(frame,(x,top+20))
                draw.text((x+4,top+174),f'~{idx*row["step"]:.2f}s',fill="white")
    sheet.save(SCRATCH / f"{label}-{group//6+1}.jpg",quality=88)
