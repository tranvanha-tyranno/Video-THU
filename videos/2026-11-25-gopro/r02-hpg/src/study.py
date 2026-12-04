from pathlib import Path
import cv2, numpy as np, json
from PIL import Image,ImageDraw
V=Path(__file__).resolve().parents[3]; D=Path(__file__).resolve().parents[1]/'study';D.mkdir(parents=True,exist_ok=True)
def study():
    for name,path in [('hpg',V/'2026-11-25-hoa-phat/r08-mo-kenh/Hoa-Phat-mo-kenh.mp4'),('old',V/'2026-11-25-gopro/exports/GoPro-OVA-16x9.mp4')]:
        c=cv2.VideoCapture(str(path));fps=c.get(5); frames=int(c.get(7)); sheet=Image.new('RGB',(1200,8*151));d=ImageDraw.Draw(sheet)
        for i,t in enumerate([7,19.7,42.9,48,65,101,130,170,210,248,280,317,351,390,428,453,482,503,524,546,50,50.6,51.2,51.8,112,112.6,113.2,113.8,481,481.8,482.6,483.4]):
            c.set(0 if False else cv2.CAP_PROP_POS_FRAMES,int(t*fps));ok,f=c.read();assert ok
            x=i%4*300;y=i//4*151;sheet.paste(Image.fromarray(cv2.resize(f,(260,146))[:,:,::-1]),(x,y));d.text((x+260,y+62),str(t),fill='white')
        c.release();sheet.save(D/(name+'.jpg'),quality=88);print(name,frames,fps)
if __name__=='__main__':study()
