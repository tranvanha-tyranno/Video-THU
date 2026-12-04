from pathlib import Path
import json,subprocess,math
import numpy as np
from scipy.io import wavfile
import imageio_ffmpeg
B=Path(__file__).resolve().parent;C=B.parents[2]/'workflows/reference-video/cinematic';N=17550;P=3510;SR=48000
def alloc(weights,total):
 w=np.array(weights);raw=w/w.sum()*total;v=np.floor(raw).astype(int);v[np.argsort(v-raw)[:total-v.sum()]]+=1;return v.tolist()
def stamp(f):
 ms=round(f*1000/30);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
def write(file,obj):file.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf8')
def main():
 tl=json.loads((B/'voice.json').read_text(encoding='utf8'));plan={p['id']:p for p in json.loads((B/'photo-plan.json').read_text(encoding='utf8'))['shots']}
 # Reserve whole spoken sentences for photos, never cut away while identifying an object.
 from itertools import product
 pictures=[s for s in tl if s['kind']=='photo']
 choices=[]
 for s in pictures:
  qs=s['parts'];options=[len(qs)]
  if len(qs)>1:options.append(len(qs)-1)
  choices.append(options)
 options=[]
 for ns in product(*choices):
  lengths=[sum(q['n'] for q in s['parts'][:i]) for i,s in zip(ns,pictures)]
  overhead=P-sum(lengths)
  if overhead>=sum(ns)*2:options.append((abs(overhead-sum(ns)*5)+sum(abs(n/30-plan[s['id']]['seconds'])*.4 for n,s in zip(lengths,pictures)),ns))
 assert options,'Not enough photo quota for descriptive clauses.'
 ns=dict(zip((s['id'] for s in pictures),min(options)[1]));expanded=[]
 for s in tl:
  if s['id'] not in ns:expanded.append(s);continue
  n=ns[s['id']];parts=s['parts'];expanded.append(dict(s,parts=parts[:n]))
  if parts[n:]:expanded.append(dict(s,id=s['id']+'-after',kind='bridge',parts=parts[n:]))
 tl=expanded
 for s in tl:s['speech']=sum(q['n'] for q in s['parts'])
 total=sum(s['speech'] for s in tl);print('speech sec',total/30,'headroom',(N-total)/30,flush=True)
 assert total+len(tl)*2<N,'Trim script without speeding up takes.'
 # Natural punctuation and reading beats; ident uses its original 1.8 s.
 tl[0]['frames']=54
 for group,budget in [([s for s in tl if s['kind']=='photo'],P),([s for s in tl if s['kind']!='photo' and s['id']!='ident'],N-P-54)]:
  gapFrames=budget-sum(s['speech'] for s in group);assert gapFrames>=0
  for s,extra in zip(group,alloc([len(s['parts'])+.7 for s in group],gapFrames)):s['frames']=s['speech']+extra
 photos=[s for s in tl if s['id'] in plan]
 # Fit complete photo-led sections where possible, spill only into the explanatory tail.
 spans=alloc([s['frames'] for s in photos],P)
 if sum(s['frames'] for s in photos)<P:
  diff=P-sum(s['frames'] for s in photos)
  for s,d in zip(photos,alloc([len(s['parts']) for s in photos],diff)):s['frames']+=d
  others=[s for s in tl if s not in photos and s['id']!='ident']
  for s,d in zip(others,alloc([s['frames']-s['speech'] for s in others],diff)):s['frames']-=d
  spans=[s['frames'] for s in photos]
 for s,n in zip(photos,spans):
  assert n<=s['frames'];s['photoFrames']=n
 mix=np.zeros(N*1600,np.float32);subs=[];f=0;cues=[];rng=np.random.default_rng(42);photoLog=[]
 for s in tl:
  s['fromFrame']=f;local=0
  gap=alloc([1]*(len(s['parts'])-1)+[1.6],s['frames']-s['speech'])
  for q,g in zip(s['parts'],gap):
   q['fromFrame']=local;rate,a=wavfile.read(B/'takes'/q['file']);assert rate==SR
   st=(f+local)*1600;mix[st:st+len(a)]+=a.astype('float32')/32768
   subs.append(f"{len(subs)+1}\n{stamp(f+local)} --> {stamp(f+local+q['n'])}\n{q['text']}\n")
   local+=q['n']+g
  assert local==s['frames']
  if s['id'] in plan:photoLog.append(dict(id=s['id'],source=plan[s['id']]['article'],asset=plan[s['id']]['url'],startFrame=f,endFrameExclusive=f+s['photoFrames'],spoken=[q['text'] for q in s['parts']],display=s['title']))
  def cue(t,kind,dur,amp):
   t=int(t);at=(f+t)*1600;z=np.arange(min(round(dur*SR),len(mix)-at))/SR
   if not len(z):return
   env=np.minimum(1,z/.012)*np.minimum(1,(z[-1]-z)/.025)
   if kind=='paper':sig=rng.normal(0,.6,len(z))*np.sin(np.pi*z/dur)**2
   elif kind=='rail':sig=(np.sin(2*np.pi*90*z)+.2*np.sin(2*np.pi*183*z))*env
   elif kind=='lamp':sig=(np.sin(2*np.pi*660*z)+.4*np.sin(2*np.pi*990*z))*np.exp(-5*z)*env
   else:sig=(np.sin(2*np.pi*169*z)+.4*np.sin(2*np.pi*427*z)+rng.normal(0,.13,len(z)))*np.exp(-19*z)*env
   mix[at:at+len(z)]+=sig*amp;cues.append(dict(frame=f+t,action=kind,seconds=dur,gain=amp,source='original synthesis',trigger=next(q['text'] for q in reversed(s['parts']) if q['fromFrame']<=t)))
  anchor=lambda i:s['parts'][min(i,len(s['parts'])-1)]['fromFrame']
  if s['id'] in ('sale','cost'):
   m=anchor(3) or s['frames'];cue(31*m/200,'contact',.26,.08);cue(55*m/200,'rail',max(.3,60*m/6000),.034);cue(143*m/200,'contact',.45,.10)
  elif s['id'] in ('ident','bye'):cue(8 if s['id']=='ident' else anchor(1),'lamp',.6,.04)
  elif s['kind'] in ('profit','base','three','one','calendar','ledger','analyst'):cue(anchor(1),'paper',.3,.04)
  elif s['kind'] in ('flow','volume','rate'):cue(anchor(2),'contact',.28,.05)
  f+=local
 assert f==N and sum(s.get('photoFrames',0) for s in tl)==P
 for i,at in enumerate(np.arange(.64,N/30,2.06)):
  st=round(at*SR);z=np.arange(min(2*SR,len(mix)-st))/SR
  pitch=[146.83,220,261.63,196,164.81,246.94,293.66,196][i%8]
  mix[st:st+len(z)]+=.015*(1-np.exp(-36*z))*np.exp(-2.3*z)*(np.sin(2*np.pi*pitch*z)+.18*np.sin(4*np.pi*pitch*z))
 mix[-16000:]*=np.linspace(1,0,16000)
 wavfile.write(B/'mix-source.wav',SR,mix)
 out=B/'public/long/mix.wav'
 subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-i',str(B/'mix-source.wav'),'-af','loudnorm=I=-16:TP=-4.8:LRA=8','-ar','48000',str(out)],check=True)
 write(B/'timeline.json',tl);write(C/'src/hpg-long/clock.json',tl);write(B/'photos-final.json',photoLog);write(B/'foley.json',cues)
 (B/'HPG-vi.srt').write_text('\n'.join(subs),encoding='utf8')
 (B/'loi-phien-am.txt').write_text('\n'.join(q['read'] for s in tl for q in s['parts']),encoding='utf8')
if __name__=='__main__':main()
