"""r02 event-driven Foley pass, with retained stems and measured receipts."""
import json,hashlib,shutil,subprocess,math
from pathlib import Path
import numpy as np
from samsung_sound import decode,write,ff,FF
ROOT=Path(__file__).resolve().parents[2];OLD=ROOT/'videos/2026-11-24-samsung-kiem-tien';B=OLD/'r02-energy';PUB=ROOT/'workflows/reference-video/cinematic/public/samsung-energy'
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def main():
 plan=json.loads((B/'timeline.json').read_text(encoding='utf-8'));n=round(plan['durationFrames']/30*48000)
 ff('-i',B/'audio/narration.wav','-af','loudnorm=I=-16.8:TP=-6:LRA=8','-ar','48000','-ac','2',B/'audio/voice-normalized.wav');voice=decode(B/'audio/voice-normalized.wav')[:n]
 assets=json.loads((B/'assets/sfx-manifest.json').read_text(encoding='utf-8'));sounds={k:decode(B/a['path']) for k,a in assets.items()};fx=np.zeros_like(voice);cues=[]
 def place(time,key,action,scene,dur=.42,gain=.12):
  src=sounds[key];power=np.max(np.abs(src),axis=1);peak=power.max();active=np.where(power>peak*.045)[0];offset=max(0,int(active[0])-96) if len(active) else 0
  # Trim source silence before cropping; cue marks actual audible onset, not file head.
  a=src[offset:offset+round(dur*48000)].copy();a*=gain/max(float(np.max(np.abs(a))),1e-8);targetRMS=.038 if key not in ['k2','key'] else .03;a*=min(5.,targetRMS/max(float(np.sqrt(np.mean(a*a))),1e-8));a=.24*np.tanh(a/.24);fade=min(192,len(a)//4);a[:fade]*=np.linspace(0,1,fade)[:,None];a[-fade:]*=np.linspace(1,0,fade)[:,None]
  start=round(time*48000);length=min(n-start,len(a))
  if length<=0:return
  fx[start:start+length]+=a[:length];v=voice[start:start+length];vrms=float(np.sqrt(np.mean(v*v)));frms=float(np.sqrt(np.mean(a[:length]*a[:length])))
  cues.append(dict(time=time,frame=round(time*30),scene=scene,action=action,asset=key,duration=length/48000,sourceTrimSeconds=offset/48000,requestedPeakGainBeforeCompression=gain,actualPeak=float(np.max(np.abs(a[:length]))),targetRMS=targetRMS,sfxRMSDBFS=20*math.log10(frms+1e-10),voiceRMSDBFS=20*math.log10(vrms+1e-10),relativeRMSDB=20*math.log10((frms+1e-10)/(vrms+1e-10))))
 events={
 'hook':[(.85,'crate','mức quý vượt mốc năm',.3,.14)],'source-pair':[(.05,'page','mở nguồn so sánh',.4,.1)],
 'explode':[(.85,'machine','nắp tách khỏi thân máy',.45,.12)],'portal':[(.65,'door','cửa mở, theo chip vào xưởng',.5,.13)],
 'purchase':[(.7,'key','thẻ chạm máy thanh toán',.25,.12),(1.65,'crate','máy về tay người mua',.4,.14)],
 'devices':[(.7,'crate','thiết bị đầu đến nhà',.28,.1),(1.16,'crate','thiết bị cuối đặt xuống',.28,.1)],
 'order-in':[(1.2,'paper','đơn tới khách doanh nghiệp',.45,.12)],'deliver':[(1.2,'crate','khay hàng về đúng tay',.4,.14)],
 'engine':[(.85,'crate','mảng linh kiện chiếm phần lớn',.32,.12)],'share':[(.85,'crate','phần bán dẫn đi hết thanh',.32,.12)],
 'rack':[(.95,'machine','khay bộ nhớ vào máy chủ',.45,.14)],'stack':[(.5,'crate','lớp đầu ghép',.25,.11),(1.01,'crate','lớp cuối ghép',.25,.12)],
 'bandwidth':[(1.4,'k2','tác vụ hoàn thành khi dữ liệu kịp',.15,.13)],'bottleneck':[(.65,'machine','dòng nguyên liệu chạm cổng chặn',.3,.09)],
 'margin-base':[(.85,'paper','chi phí và phần lãi tách vào hai ngăn',.45,.14)],'margin-raise':[(.75,'crate','phần tăng thêm tới ngăn lãi',.38,.16)],'margin-result':[(.2,'k2','lãi giả định20thành40',.15,.12)],
 'bill':[(.65,'rustle','hóa đơn được đỡ lại',.5,.14)],'cost-rise':[(.83,'paper','chi phí lấy bớt phần lãi',.4,.13)],'mix':[(1.05,'crate','khay theo yêu cầu đặt đúng vị trí',.35,.12)],
 'button':[(.45,'key','bấm nút không tạo được hàng ngay',.25,.11)],'build':[(.6,'machine','lắp thiết bị đầu',.38,.13),(.96,'machine','lắp thiết bị cuối',.38,.13)],
 'test':[(.8,'machine','đầu kiểm chạm chip',.35,.15),(2.05,'machine','đầu kiểm chạm khay tiếp',.3,.14),(2.8,'crate','khay tách nhánh',.3,.12)],
 'install':[(.85,'crate','linh kiện vào khe',.35,.15)],'accept':[(.4,'k2','khách xác nhận đạt',.15,.13),(1.65,'crate','khách nhận hàng',.4,.14)],
 'restock':[(.55,'crate','kho được bổ sung',.38,.13)],'withdraw':[(.55,'paper','đơn mua được rút',.5,.13)],'cycle-drop':[(.45,'paper','giá và phần lãi hạ',.4,.12)],
 'calendar':[(.4,'page','lịch sang quý ba',.4,.12)],'payoff':[(.85,'crate','động cơ lợi nhuận lộ rõ',.35,.15)]}
 for s in plan['scenes']:
  first=[q for q in s['shots'] if q['part']==0]
  for q in first:
   v=q['view'];duration=q['phaseDuration']
   for dt,key,action,dur,gain in events.get(v,[]):
    if s['id']=='e06' and v=='rack':dt+=2.4
    if dt<duration-.08:place(s['start']+q['phaseStart']+dt,key,action,s['id'],dur,gain)
   if v.startswith('evidence-'):place(s['start']+q['phaseStart']+.12,'page','trang gốc, khoanh ô số',s['id'],.45,.11)
  if s['id']=='e08':
   q=next(q for q in first if q['view']=='shortage')
   for i in range(3):place(s['start']+q['phaseStart']+1.28+i*.5,'crate',f'người{i+1}nhận khay',s['id'],.3,.14)
 # Use the corporate cue already licensed/archived; retire the previous yoga/chill sequence.
 records=json.loads((ROOT/'videos/2026-11-23-vingroup-75-ty/r02/audio/asset-manifest.json').read_text(encoding='utf-8'))['assets'];r=next(x for x in records if x['id']=='mixkit-634');track=decode(ROOT/'videos/2026-11-23-vingroup-75-ty/r02'/r['batch_relative_path']);track*=.014/max(float(np.sqrt(np.mean(track*track))),1e-8)
 music=np.tile(track,(int(np.ceil(n/len(track))),1))[:n].copy();fade=48000;music[:fade]*=np.linspace(0,1,fade)[:,None];music[-2*fade:]*=np.linspace(1,0,2*fade)[:,None]
 energy=np.array([np.mean(voice[i:i+2400]**2) for i in range(0,n,2400)]);duck=np.interp(np.arange(n),np.arange(len(energy))*2400,np.where(energy>.0002,.36,1.));music*=duck[:,None]
 # Brief 80ms bed dip before each main physical contact keeps the transient distinct.
 for c in cues:
  a=max(0,round((c['time']-.08)*48000));z=min(n,round((c['time']+.2)*48000));music[a:z]*=.6
 write(B/'audio/music-bed.wav',music);write(B/'audio/sfx-stem.wav',fx);write(B/'audio/mix-raw.wav',voice+music+fx)
 ff('-i',B/'audio/mix-raw.wav','-af','loudnorm=I=-16:TP=-5:LRA=8','-ar','48000','-ac','2',B/'audio/final-mix.wav');shutil.copy2(B/'audio/final-mix.wav',PUB/'final-mix.wav')
 save(B/'audio/sound-cues.json',cues);save(B/'audio/music-manifest.json',[dict(id=r['id'],title=r['title'],creator=r['creator'],sourceURL=r['source_url'],license=r['license'],licenseURL=r['license_url'],sha256=r['sha256'],scope='Previously archived original licensed music, no raw stock delivery')]);(B/'audio/CREDITS.txt').write_text('Music: '+r['title']+' — '+r['creator']+'; '+r['source_url']+'; Mixkit Stock Music Free License.\nSFX: archived Mixkit SFX Free License and Kenney CC0; individual sources/hash in assets/sfx-manifest.json.\nRaw sources not redistributed separately.\n',encoding='utf-8')
 print('ENERGY MIX',len(cues),'physical cues; trimmed onsets; corporate bed; final measurement pending',flush=True)
if __name__=='__main__':main()
