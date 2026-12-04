"""Read the exported MP4; verify duration, decode and selected motion windows."""
import json,re,subprocess
import cv2
import numpy as np
from PIL import Image, ImageDraw
import imageio_ffmpeg
from hpg_r02 import B

def main():
    master=B/'Hoa-Phat-r02-final.mp4';q=B/'qa';ff=imageio_ffmpeg.get_ffmpeg_exe()
    tl=json.loads((B/'timeline.json').read_text(encoding='utf8'))
    total=tl[-1]['fromFrame']+tl[-1]['frames']
    sets={'overview':[s['fromFrame']+s['frames']//2 for s in tl]}
    for scene,frames in [('ident',[0,6,13,20,30,46,53]),('sale',[0,16,29,31,33,40,57,80,105,118,137,143,146,154,175,190,198,200]),('cost',[0,2,8,17,30,65,102,142,145,169,195,219]),('bye',[0,44,70,104,112,143,175,210])]:
        s=next(s for s in tl if s['id']==scene);sets[scene]=[s['fromFrame']+f for f in frames]
    need=set().union(*sets.values()); imgs={}
    c=cv2.VideoCapture(str(master));assert (int(c.get(3)),int(c.get(4)),c.get(5))==(1920,1080,30)
    i=0
    while True:
        ok,im=c.read()
        if not ok:break
        if i in need: imgs[i]=cv2.cvtColor(cv2.resize(im,(384,216),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)
        i+=1
    c.release();assert i==total,(i,total)
    for scene,frames in sets.items():
        sheet=Image.new('RGB',(4*384,((len(frames)+3)//4)*238),'#172839')
        draw=ImageDraw.Draw(sheet)
        for j,f in enumerate(frames):
            x=j%4*384;y=j//4*238;sheet.paste(Image.fromarray(imgs[f]),(x,y));draw.text((x+9,y+218),str(f),fill='white')
        sheet.save(q/(scene+'-final.jpg'),quality=91)
    proc=subprocess.run([ff,'-hide_banner','-nostats','-i',str(master),'-vn','-af','loudnorm=I=-16:TP=-4:LRA=8:print_format=json','-f','null','-'],capture_output=True,text=True,check=True)
    measurement=json.loads(re.search(r'\{\s*"input_i".*?\}',proc.stderr,re.S)[0])
    result=dict(file=master.name,frames=i,fps=30,size=[1920,1080],seconds=i/30,audio=measurement,reviewedSamples=sets)
    (q/'measurements.json').write_text(json.dumps(result,indent=2),encoding='utf8');print(i,measurement['input_i'],measurement['input_tp'])
    for name,first,last in [('Mo-dau','ident','hook'),('Hai-chuyen-thep','sale','cost')]:
        a=next(s for s in tl if s['id']==first);b=next(s for s in tl if s['id']==last)
        subprocess.run([ff,'-y','-loglevel','error','-ss',str(a['fromFrame']/30),'-i',str(master),'-t',str((b['fromFrame']+b['frames']-a['fromFrame'])/30),'-vf','scale=960:540','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-b:a','160k',str(q/(name+'.mp4'))],check=True)
if __name__=='__main__': main()
