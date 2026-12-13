from pathlib import Path
import json,math,sys,numpy as np
from scipy.io import wavfile
B=Path(__file__).resolve().parents[1];R=B.parents[3];S=48000
V={i:json.loads((B/f'logs/v{i}.json').read_text('utf8'))for i in [42,23,97]}
seeds=[42,42,97,42,42,42,97,97,42,23,23,23,97,23,97,97,42,97,42,42,97,97,23,23,97,97,97,23,23,42,97,42]
items=[V[s][j] for j,s in enumerate(seeds)]; N=3600;total=N*1600
core=np.array([int(math.ceil((x['last']+880)/1600)) for x in items]);rest=N-core.sum();assert rest>=9*32
pauses=np.array([1.75,1.12,1.26,1.48,1.26,1.02,.95,.85,.96,1.12,.91,.9,.8,1.12,.81,.82,1.16,.8,1.2,.82,.78,1.,1.18,.91,.81,1.,.72,1.04,.82,1.03,2.1,1.8]);pad=np.rint(rest*pauses/pauses.sum()).astype(int);pad[-1]+=rest-pad.sum()
starts=np.cumsum(np.r_[0,core+pad]);v=np.zeros(total,'f')
for j,t in enumerate(items):
 start=int(starts[j]);end=int(starts[j+1]);sr,y=wavfile.read(B/'audio'/t['file']);assert sr==S
 y=y.astype('f')/32768;y=y[:min(len(y),(end-start)*1600-32)];assert t['last']<len(y)-512;y[:140]*=np.linspace(0,1,140);y[-400:]*=np.linspace(1,0,400);y*=.105/y[:t['last']].std();v[start*1600:start*1600+len(y)]=y
 t.update(start=start,end=end,vstart=round(start/30+t['first']/S,4),vend=round(start/30+t['last']/S,4));print(t['id'],start,end,' / ',round(start/30,2),round(t['vend'],2),'gap',round(end/30-t['vend'],2));
assert starts[-1]==3600
(B/'src/selected.json').write_text(json.dumps(items,indent=2,ensure_ascii=False),'utf8');(B/'timeline.json').write_text(json.dumps([{k:x[k] for k in ['id','start','end','vstart','vend','file','text','say','seed']} for x in items],ensure_ascii=False,indent=2),'utf8');wavfile.write(B/'audio/vo.wav',S,np.int16(np.clip(v,-.999,.999)*32767));
for k,name in [('text','loi-goc'),('say','loi-phien-am')]: (B/f'src/{name}.txt').write_text('\n'.join(x[k]for x in items),'utf8')
(R/'workflows/reference-video/cinematic/src/float-lab/cuts.json').write_text(json.dumps({**{x['id']:x['start'] for x in items},'end':3600},indent=2)+'\n','utf8')

