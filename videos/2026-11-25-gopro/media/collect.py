"""Fetch permissively licensed source works and preserve provenance and inspection sheets."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import time
import urllib.parse

import requests
from bs4 import BeautifulSoup
from PIL import Image, ImageDraw
import imageio_ffmpeg

BASE = Path(__file__).resolve().parent
UA = "VideoTHU-research/1.0 (https://github.com/tyranno; educational film research)"
FILES = {
    "karma": "GoPro Karma Drone- flying in Valencia.webm",
    "enduro": "Enduro Madeira Island, GoPro.webm",
    "underwater": "Underwater Videos 8.webm",
    "kite": "GoPro HD Kite Season12.webm",
    "helmet": "Downhill footage taken with GoPro on a Fullface helmet installed with NINJA MOUNT.ogv",
    "film-hero": "GoPro Hero (film camera), front.jpg",
}

def run(*args):
    return subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-y", *map(str, args)], check=True)

def fetch(k, name):
    url = "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(name.replace(" ", "_"))
    sess = requests.Session()
    sess.headers.update({"User-Agent": UA})
    resp = sess.get(url, timeout=50)
    resp.raise_for_status()
    (BASE/f"{k}.html").write_bytes(resp.content)
    soup = BeautifulSoup(resp.content, "html.parser")
    original = soup.select_one(".fullMedia a")["href"]
    lic = soup.select_one(".licensetpl_short").get_text(" ", strip=True)
    licurl = soup.select_one(".licensetpl_link")["href"] if soup.select_one("a.licensetpl_link") else soup.select_one(".licensetpl_link").get_text(strip=True)
    table = soup.select_one("table.fileinfotpl-type-information")
    info = table.get_text(" ", strip=True)
    author = table.select_one("#fileinfotpl_aut").find_next_sibling().get_text(" ", strip=True)
    file = BASE / (k+Path(name).suffix.lower())
    if not file.exists():
        for attempt in range(3):
            try:
                with sess.get(original, stream=True, timeout=(40,80)) as response:
                    response.raise_for_status()
                    with file.with_suffix(".download").open("wb") as out:
                        for block in response.iter_content(1<<19):
                            out.write(block)
                file.with_suffix(".download").replace(file)
                break
            except requests.RequestException:
                if attempt==2:
                    raise
                time.sleep(2+attempt*4)
    record = dict(file="media/"+file.name, title=name, credit=author, license=lic, license_url=licurl,
                  url=url, original=original, sha256=hashlib.file_digest(file.open("rb"),"sha256").hexdigest(),
                  source_description=info, categories=[a.text for a in soup.select("#catlinks li a")])
    (BASE/f"{k}.json").write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding="utf8")
    if file.suffix!=".jpg":
        run("-i", file, "-an", "-vf", "fps=1/4,scale=236:-2:flags=lanczos,pad=240:180:(ow-iw)/2:(oh-ih)/2,tile=5x9", "-frames:v",1,BASE/f"{k}-samples.jpg")
    print(k, file.stat().st_size, lic, author,flush=True)

if __name__=="__main__":
    for k in sys.argv[1:] or FILES:
        fetch(k,FILES[k])
