from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/".vendor"))
from playwright.sync_api import sync_playwright
import json
from PIL import Image
B=Path(__file__).resolve().parents[1];P=B/'exports/Roman-Tat-mot-ngoi-sao-9x18.mp4';D=B/'frames/master';out=B/'.renders/phone.html'
out.write_text('''<!doctype html><meta charset=utf-8><style>*{margin:0;background:#050b11}video{display:block;width:360px;height:720px;object-fit:contain}</style><video playsinline preload=auto src="../exports/Roman-Tat-mot-ngoi-sao-9x18.mp4"></video>''','utf8')
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='chrome',headless=True,args=['--allow-file-access-from-files','--autoplay-policy=no-user-gesture-required','--mute-audio']);page=browser.new_page(viewport={'width':360,'height':720},device_scale_factor=1);page.goto(out.as_uri());page.wait_for_function('document.querySelector("video").readyState>=2',timeout=15000)
 page.evaluate('''async()=>{const v=document.querySelector('video');window.track=[];function got(time,m){track.push(m.mediaTime);v.requestVideoFrameCallback(got)}v.requestVideoFrameCallback(got);await v.play()}''');
 frames=[]
 for t in [1.8,4.6,8.9,13.35,15.2,16.5,18.6,19.48,20.9,22.2,23.8,25.3,26.1,28.15,29.85,31.61,35.92,38.36,41.15,44.75,47.21,50.1,53.45,56.18,59.56]:
  page.wait_for_function('document.querySelector("video").currentTime>='+str(t),timeout=16000);fr=D/f'play-{t:.2f}.png';page.screenshot(path=str(fr));frames.append(fr)
 page.wait_for_function('document.querySelector("video").ended',timeout=6000);q=page.evaluate('''()=>{const v=document.querySelector('video');const m=v.getVideoPlaybackQuality();return {duration:v.duration,ended:v.ended,width:v.videoWidth,height:v.videoHeight,frames:m.totalVideoFrames,dropped:m.droppedVideoFrames,callbacks:track.length,first:track[0],last:track.at(-1),error:v.error?.message}}''');print(q,flush=True);(B/'logs/phone-playback.json').write_text(json.dumps(q,indent=2),'utf8');browser.close()
img=Image.new('RGB',(1050,2100));
for i,fr in enumerate(frames):img.paste(Image.open(fr).resize((210,420),Image.Resampling.LANCZOS),(i%5*210,i//5*420))
img.save(D/'playback.jpg',quality=94)
