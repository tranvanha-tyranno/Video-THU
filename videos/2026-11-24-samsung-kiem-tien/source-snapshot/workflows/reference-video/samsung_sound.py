"""Measured voice-first mix from recorded CC0/Mixkit files, with semantic cues."""
import json,subprocess,hashlib,wave,shutil,re
from pathlib import Path
import numpy as np
import requests,imageio_ffmpeg
ROOT=Path(__file__).resolve().parents[2];B=ROOT/'videos/2026-11-24-samsung-kiem-tien';PUB=ROOT/'workflows/reference-video/cinematic/public/samsung-film';FF=imageio_ffmpeg.get_ffmpeg_exe()
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def decode(p):
 r=subprocess.run([FF,'-v','error','-i',str(p),'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True,check=True);return np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy()
def write(p,a):
 with wave.open(str(p),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(48000);w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes())
def ff(*args):return subprocess.run([FF,'-v','error','-y',*map(str,args)],check=True,capture_output=True)
def main():
 plan=json.loads((B/'timeline.json').read_text(encoding='utf-8'));n=round(plan['durationFrames']/30*48000)
 ff('-i',B/'audio/narration.wav','-af','loudnorm=I=-16.8:TP=-5.5:LRA=8','-ar','48000','-ac','2',B/'audio/narration-normalized.wav')
 voice=decode(B/'audio/narration-normalized.wav')[:n];music=np.zeros_like(voice);fx=np.zeros_like(voice)
 kit=Path('C:/Users/tyranno/.codex/skills/sound-effects/sfx');manifest=json.loads((kit/'manifest.json').read_text())
 dest=B/'assets/sfx';dest.mkdir(exist_ok=True);assets={}
 names=['click/kenney-interface-click-001.ogg','click/kenney-interface-select-001.ogg','click/kenney-interface-select-002.ogg','click/kenney-interface-select-003.ogg','click/kenney-interface-toggle-001.ogg','click/kenney-interface-toggle-002.ogg','transition/kenney-interface-scroll-001.ogg','transition/kenney-interface-maximize-005.ogg']
 for i,name in enumerate(names):
  rec=next(a for a in manifest['bundled'] if a['file']==name);p=dest/Path(name).name;shutil.copy2(kit/name,p);assets[f'k{i}']={**rec,'path':str(p.relative_to(B)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'licenseCheck':'Kenney interface-sounds CC0 source page checked 2026-11-24'}
 runtime=[('paper',1530,'Paper slide','paper'),('page',1104,'Page turn single','paper'),('rustle',2379,'Papers being moved or wrinkling','paper'),('keys',2531,'Typing on a laptop keyboard','keyboard'),('key',2533,'Single key type','keyboard'),('door',1908,'Cupboard soft sliding door','doors'),('machine',3117,'Mechanical technology movements','robot'),('crate',3154,'Mechanical crate pick up','robot'),('steps',543,'Footsteps in a tunnel loop','footsteps')]
 for key,id,title,cat in runtime:
  u=f'https://assets.mixkit.co/active_storage/sfx/{id}/{id}-preview.mp3';p=dest/f'mixkit-{id}.mp3'
  if not p.exists():r=requests.get(u,timeout=30);r.raise_for_status();p.write_bytes(r.content)
  assets[key]=dict(path=str(p.relative_to(B)),title=title,source_url=f'https://mixkit.co/free-sound-effects/{cat}/',download_url=u,license='Mixkit SFX Free License',license_url='https://mixkit.co/license/modal/sfxFree/',sha256=hashlib.sha256(p.read_bytes()).hexdigest(),licenseCheck='Official Mixkit SFX Free License checked 2026-11-24; online educational video; no standalone redistribution',provenance='Provider preview MP3, not lossless original')
 sounds={key:decode(B/a['path']) for key,a in assets.items()};cues=[]
 def place(time,key,dur,gain,scene,phrase,action):
  a=sounds[key][:round(dur*48000)].copy();a*=gain/max(float(np.max(np.abs(a))),1e-6);fade=min(960,len(a)//3)
  if fade:a[:fade]*=np.linspace(0,1,fade)[:,None];a[-fade:]*=np.linspace(1,0,fade)[:,None]
  start=max(0,round(time*48000));length=min(len(a),n-start)
  if length>0:fx[start:start+length]+=a[:length];cues.append(dict(time=time,frame=round(time*30),scene=scene,phrase=phrase,action=action,asset=key,duration=length/48000,peakGain=gain))
 def at(scene,phrase,fallback):
  clean=lambda text:re.sub(r'[.,;:!?]','',text.lower()).split()
  words=clean(scene['text']);target=clean(phrase)
  i=next((i for i in range(len(words)) if words[i:i+len(target)]==target),None)
  return scene['wordTimes'][i] if i is not None else fallback
 for si,s in enumerate(plan['scenes']):
  special={
   's17':[(6.2,'k4','lô đầu bắt đầu rời kho sau tư liệu'),(7.3,'crate','người mua thứ nhất nhận hàng'),(8.7,'crate','người mua thứ hai nhận hàng'),(10.1,'crate','người mua thứ ba nhận hàng'),(11.4,'paper','đơn thứ tư phải chờ')],
   's04':[(at(s,'chọn điện thoại',.8),'k1','chọn máy'),(at(s,'thanh toán',1.7),'key','thẻ chạm máy thanh toán'),(at(s,'mang máy về',2.5),'crate','nhận máy'),(at(s,'giá bán của chiếc máy',7)+1,'paper','chi phí tách khỏi doanh thu')],
   's23':[(2.55,'machine','đầu kiểm chạm chip'),(at(s,'khay đạt yêu cầu',7),'k2','khay đạt đi thẳng'),(at(s,'khay chưa đạt',9.7)-.5,'machine','đầu kiểm chạm khay tiếp'),(at(s,'khay chưa đạt',9.7),'crate','khay chưa đạt chuyển nhánh')],
   's24':[(at(s,'lắp linh kiện',6.8),'crate','đặt linh kiện vào khe'),(at(s,'chạy kiểm tra',8.5),'key','bắt đầu kiểm'),(at(s,'xác nhận',10.5),'k2','khách xác nhận'),(at(s,'xác nhận',10.5)+4,'crate','bàn giao linh kiện')],
   's25':[(1,'crate','chuyển linh kiện'),(at(s,'không cộng đơn giản',11),'paper','đối chiếu cặp nội bộ'),(at(s,'không cộng đơn giản',11)+2,'rustle','loại cặp nội bộ'),(at(s,'không cộng đơn giản',11)+3,'k1','giữ giao dịch bên ngoài')]
  }.get(s['id'])
  if special:
   for local,key,action in special:place(s['start']+local,key,.55,.044,s['id'],action,action)
   continue
  for i,c in enumerate(s['cues']):
   # Scene-specific actions, not every cut. Visual contact delays are shared below.
   if s['kind'] in ['evidence','source-compare','update']:
    if i not in [0,2]:continue
    key='page' if i==0 else 'paper';delay=.05;dur=.55;gain=.055
   elif s['kind'] in ['factory','yield','qualification','components','mix','boundaries','risk']:
    key=['k4','machine','crate','k5'][i];delay=[0,.6,.2,.4][i];dur=.35;gain=.045
   elif s['kind'] in ['memory','bandwidth','hbm','storage','server-real']:
    key=['key','k1','k3','k0'][i];delay=.15;dur=.4;gain=.038
   elif s['kind'] in ['margin','cost-change'] or (s['kind']=='dialogue' and s['chapter']==5):
    key=['rustle','paper','k6','k2'][i];delay=.1;dur=.65;gain=.05
   elif s['kind'] in ['shop','dialogue','application','payoff','host','outro','portfolio','scope','two-sides']:
    key=['steps','k1','key','door'][i];delay=[.3,.4,.5,.1][i];dur=.55;gain=.035
   else:key=['paper','k1','k2','k7'][i];delay=.05;dur=.45;gain=.04
   place(s['start']+c['time']+delay,key,dur,gain,s['id'],c['phrase'],c['action'])
 # Use local, provider-delivered licensed tracks already archived by the project.
 old=ROOT/'videos/2026-11-23-vingroup-75-ty/r02';records=json.loads((old/'audio/asset-manifest.json').read_text(encoding='utf-8'))['assets'];musicRecords=[]
 ranges=[(0,155,'mixkit-419'),(150,325,'mixkit-634'),(320,plan['durationFrames']/30,'mixkit-723')]
 for start,end,id in ranges:
  r=next(r for r in records if r['id']==id);src=old/r['batch_relative_path'];a=decode(src);a*=.009/max(float(np.sqrt(np.mean(a*a))),1e-6)
  length=round((end-start)*48000);bed=np.tile(a,(int(np.ceil(length/len(a))),1))[:length].copy();fade=min(240000,len(bed)//2);bed[:fade]*=np.linspace(0,1,fade)[:,None];bed[-fade:]*=np.linspace(1,0,fade)[:,None];idx=round(start*48000);music[idx:idx+length]+=bed
  musicRecords.append(dict(id=id,title=r['title'],creator=r['creator'],sourceURL=r['source_url'],license=r['license'],licenseURL=r['license_url'],sha256=r['sha256'],start=start,end=end,licenseChecked='Mixkit official musicFree terms checked 2026-11-24 for YouTube/social/education; no standalone stock delivery'))
 energy=np.array([np.mean(voice[i:i+3840]**2) for i in range(0,n,3840)]);duck=np.interp(np.arange(n),np.arange(len(energy))*3840,np.where(energy>.0002,.33,1.0));music*=duck[:,None]
 # Voiced opening and ending get a clean, short music breath.
 write(B/'audio/music-bed.wav',music);write(B/'audio/sfx-stem.wav',fx);write(B/'audio/mix-raw.wav',voice+music+fx)
 ff('-i',B/'audio/mix-raw.wav','-af','loudnorm=I=-16:TP=-4.8:LRA=8','-ar','48000','-ac','2',B/'audio/final-mix.wav');shutil.copy2(B/'audio/final-mix.wav',PUB/'final-mix.wav')
 save(B/'audio/sound-cues.json',cues);save(B/'assets/sfx-manifest.json',assets);save(B/'audio/music-manifest.json',musicRecords)
 (B/'audio/CREDITS.txt').write_text('Recorded effects: Kenney interface-sounds, CC0; Mixkit SFX listed in assets/sfx-manifest.json.\nMusic: '+ '; '.join(r['title']+' — '+r['creator']+' ('+r['sourceURL']+')' for r in musicRecords)+'\nMixkit Stock Music Free License; effects Mixkit SFX Free License.\nSound-pass workflow credit: Voxyz_ai / sound-effects skill.\n',encoding='utf-8')
 print('MIXED',len(cues),'cues',len(assets),'source files',n/48000,'seconds',flush=True)
if __name__=='__main__':main()
