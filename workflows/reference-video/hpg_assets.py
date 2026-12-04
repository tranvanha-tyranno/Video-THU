"""Rebuild the local HPG preview assets from archived originals."""
import io
import json
import subprocess
from pathlib import Path
import fitz
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.io import wavfile
from hpg_voice import B, C, P, ROOT

def pictures():
    doc=fitz.open(B/'research/issuer.pdf')
    port=Image.open(io.BytesIO(doc.extract_image(121)['image'])).convert('RGB')
    # Isolated ship lettering only, not a crop of the port or cargo.
    for l,t,r,b in [(126,257,159,265),(282,183,311,196),(431,161,443,178),(583,339,607,351),(318,326,339,342)]:
        box=tuple(round(v*port.width/880) for v in (l,t,r,b))
        port.paste(port.crop(box).filter(ImageFilter.GaussianBlur(15)),box)
    port.save(P/'port.jpg',quality=93)
    for key,page,scale,masks in [
        ('issuer',doc[2],1,[(0,0,350,89)]),
        ('market',fitz.open(B/'research/acbs.pdf')[0],2,[(20,20,168,83),(0,739,102,842)])]:
        pix=page.get_pixmap(matrix=fitz.Matrix(scale,scale))
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        draw=ImageDraw.Draw(im)
        for rect in masks: draw.rectangle(tuple(round(v*scale) for v in rect),fill='white')
        im.save(P/(key+'.png'))

def mix():
    clock=json.loads((B/'timeline.json').read_text(encoding='utf8'))
    sr=48000; spf=1600; total=sum(s['frames'] for s in clock)*spf
    mix=np.zeros(total,dtype=np.float32)
    for s in clock:
        for q in s['parts']:
            rate,a=wavfile.read(P/q['name']); assert rate==sr
            start=(s['fromFrame']+q['fromFrame'])*spf
            mix[start:start+len(a)]+=a.astype(np.float32)/32768
    # A sparse original felt-key figure; leave the evidence reads nearly dry.
    for i,at in enumerate(np.arange(.8,total/sr,1.68)):
        start=round(at*sr); n=min(sr*2,total-start);t=np.arange(n)/sr
        hz=[146.83,220,261.63,196,164.81,246.94,293.66,196][i%8]
        mix[start:start+n]+=.018*(1-np.exp(-t*31))*np.exp(-2.5*t)*(np.sin(2*np.pi*hz*t)+.18*np.sin(4*np.pi*hz*t))
    cues=[];rng=np.random.default_rng(52)
    for s in clock:
        for part,offset,kind in {'profit':[(1,7,'page')],'three':[(1,8,'page')],'base':[(0,7,'tick')],'one':[(0,7,'tick')],'sale':[(2,27,'metal')],'cost':[(1,14,'metal')],'rate':[(0,10,'tick'),(1,10,'tick')],'bye':[(1,12,'lamp')]}.get(s['id'],[]):
            q=s['parts'][part]; frame=s['fromFrame']+q['fromFrame']+offset
            start=frame*spf;t=np.arange(round(sr*(.42 if kind in ['metal','page'] else .14)))/sr
            noise=rng.normal(0,1,len(t))
            if kind=='page': a=.037*np.sin(np.pi*t/t[-1])**2*np.diff(noise,prepend=0)/2
            elif kind=='metal': a=.09*np.exp(-13*t)*(np.sin(2*np.pi*188*t)+.6*np.sin(2*np.pi*471*t)+.35*np.sin(2*np.pi*799*t))
            else: a=.065*np.exp(-86*t)*(noise*.4+np.sin(2*np.pi*(390 if kind=='lamp' else 700)*t))
            mix[start:start+len(a)]+=a
            cues.append(dict(frame=frame,trigger=q['text'],kind=kind,seconds=len(a)/sr,peak=round(float(max(abs(a))),3),source='Original procedural Foley: hpg_assets.py'))
    (B/'cues.json').write_text(json.dumps(cues,ensure_ascii=False,indent=2),encoding='utf8')
    mix[-sr//3:]*=np.linspace(1,0,sr//3)
    wavfile.write(B/'mix-dry.wav',sr,mix)
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-i',str(B/'mix-dry.wav'),'-af','loudnorm=I=-16:TP=-4.5:LRA=8','-ar','48000',str(P/'mix.wav')],check=True)

if __name__=='__main__':
    pictures()
    mix()
