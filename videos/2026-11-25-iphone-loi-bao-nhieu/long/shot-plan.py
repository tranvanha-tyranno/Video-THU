from pathlib import Path
import json
import sys
B=Path(__file__).resolve().parent
m={x['id']:x for x in json.loads((B/'media/media.json').read_text('utf-8-sig'))['clips']}
for id, url, author, action in [
 ('6754815','https://www.pexels.com/es-es/video/hombre-persona-telefono-inteligente-roto-6754815/','Tima Miroshnichenko','Tua vít được đưa tới cạnh bo mạch trong vỏ điện thoại đỏ'),
 ('7030718','https://www.pexels.com/video/a-person-repairing-electronics-7030718/','Bulat843','Đầu dụng cụ và nhíp chạm bo mạch ở bàn kỹ thuật minh họa'),
]:
 if id not in m:
  info=json.loads((B/'media/review'/(id+'.json')).read_text('utf8'))
  m[id]=dict(info,source_url=url,author=author,license='Pexels License',in_sec=0,duration_sec=info['duration'],action=action,role='Generic repair')
source = B/'media/pexels-6755155-uhd_3840_2160_25fps.mp4'
m['6755155'] = dict(file=source.name, source_url='https://www.pexels.com/video/close-up-shot-of-a-person-putting-on-the-screws-6755155/', author='Tima Miroshnichenko', license='Pexels License', in_sec=0, duration_sec=12.52, action='Đầu tua vít hạ và siết một vít trong vỏ điện thoại mở', role='Generic phone work')
data=json.loads((B/'chosen-sources.json').read_text('utf-8-sig'))
shots=[]
for scene,id,frames,beat,kind,side,top,action_frame,title,before,after,result,*overrides in data:
 s=m[id]
 source_at=overrides[0] if len(overrides)>0 and overrides[0] is not None else s['in_sec']
 available=overrides[1] if len(overrides)>1 and overrides[1] is not None else s['duration_sec']
 shots.append(dict(scene=scene,source="media/"+s['file'],url=s['source_url'],author=s['author'],
                  license=s['license'],sourceAt=source_at,available=available,frames=frames,beat=beat,
                  side=side,top=top,kind=kind,title=title,before=before,resultLabel=after,result=result,
                  actionFrame=action_frame,action=s['action'],role=s['role']))
boundary = {"logistics": (125, "6170330"), "risk": (211, "5100054")}
for shot in shots:
 if shot["scene"] in boundary:
  at, name = boundary[shot["scene"]]
  if name in shot["source"]: shot["at"] = at
(B/'shot-plan.json').write_text(json.dumps(shots,ensure_ascii=False,indent=2),'utf8')



