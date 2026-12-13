from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,sys,math,requests,bs4,concurrent.futures
B=Path(__file__).resolve().parents[1];A=B/'assets';D=B/'logs'/'evidence';D.mkdir(exist_ok=True)
a,b,c=0.1,0.2,0.3
s=a+b
assert sys.float_info.mant_dig==53 and sys.float_info.radix==2
assert repr(s)=='0.30000000000000004' and s!=c and s==math.nextafter(c,1.) and a+a==b
assert Q(a)>Q(1,10) and Q(b)>Q(2,10) and Q(c)<Q(3,10)
assert (Q(3,10)-Q(c))/(Q(s)-Q(c))==Q(1,5)
assert Q(a)+Q(b)==(Q(c)+Q(s))/2
assert int.from_bytes(__import__('struct').pack('>d',s),'big')%2==0
assert f'{s:.1f}'=='0.3' and math.isclose(s,c,abs_tol=.001,rel_tol=0) and 10+20==30
assert math.isclose(.3006,c,abs_tol=.001,rel_tol=0) and not math.isclose(.3014,c,abs_tol=.001,rel_tol=0)
assert Q(1,16)+Q(1,32)==Q(3,32) and Q(1,10)-Q(3,32)==Q(1,160)
bits=format((1<<53)//10,'053b');assert bits.startswith('00011001100110011')
log={'python':sys.version,'x':repr(s),'x == 0.3':s==c,'x formatted to 1 place':f'{s:.1f}','x - 0.3':s-c,'0.1 + 0.1 == 0.2':a+a==b,'float.hex':{str(f):f.hex() for f in [a,b,c,s]},'decimal as fraction of interval':'1/5','exact sum as fraction of interval':'1/2','midpoint rounds':'higher float has even low bit','abs_tol':0.001,'1/10 binary prefix':bits}
(B/'logs/python-checks.json').write_text(json.dumps(log,indent=2));print(log,flush=True)
urls={'python':'https://docs.python.org/3/tutorial/floatingpoint.html','math':'https://docs.python.org/3/library/math.html','free':'https://mixkit.co/license/','music':'https://mixkit.co/free-stock-music/electronic/','social':'https://mixkit.co/free-stock-music/','sfx':'https://mixkit.co/free-sound-effects/','ken-interface':'https://kenney.nl/assets/interface-sounds','ken-impact':'https://kenney.nl/assets/impact-sounds','keys':'https://mixkit.co/free-sound-effects/keyboard/','coins':'https://mixkit.co/free-sound-effects/coin/','paper':'https://mixkit.co/free-sound-effects/paper/','write':'https://mixkit.co/free-sound-effects/writing/','slice':'https://mixkit.co/free-sound-effects/kitchen/','1168':'https://assets.mixkit.co/music/1168/1168.mp3'}
for n in (41646,1666,41652,1781,18263):urls[str(n)]=json.loads((A/f'{n}.meta.json').read_text())['source']
def get(k):
 try:
  url=urls[k]; r=requests.get(url,timeout=35);r.raise_for_status();data=r.content
  path=D/(k+'.html') if '.mp3' not in url else A/(k+'.mp3');path.write_bytes(data)
  doc=bs4.BeautifulSoup(data,'html.parser') if '.html' in path.name else None
  sample=doc.get_text(' ',strip=True) if doc else ''
  if doc:(D/(k+'.txt')).write_text(sample,'utf8')
  print(k,len(data),'CC0' in sample,'Free License' in sample,('Restricted' in sample),flush=True)
  return dict(name=k,url=url,code=r.status_code,file=str(path.relative_to(B)),sha256=hashlib.sha256(data).hexdigest(),checked='2026-12-14')
 except Exception as e:print(k,str(e)[:110],flush=True);return dict(name=k,url=urls[k],error=str(e))
with concurrent.futures.ThreadPoolExecutor(5) as ex:reports=list(ex.map(get,urls))
(D/'sources.json').write_text(json.dumps(reports,indent=2),'utf8')
