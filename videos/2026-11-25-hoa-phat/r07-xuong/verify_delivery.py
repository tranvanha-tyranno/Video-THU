from produce import *
from PIL import ImageDraw
V=B/'Hoa-Phat-HRC.mp4'
def raw(args):
 return sp.check_output([F,'-hide_banner','-loglevel','error',*map(str,args)])
def mini(path):
 return np.frombuffer(raw(['-i',path,'-an','-vf','scale=80:45:flags=area','-pix_fmt','gray','-f','rawvideo','-']),np.uint8).reshape(-1,45,80)
def tc(f):
 m,sec=divmod(f/30,60);return f'{int(m):02}:{sec:05.2f}'
def main():
 a=mini(V);assert len(a)==17550
 report=[];ranges=[];files=[];aa=[];dur=0
 sr,wav=wavfile.read(B/'mix.wav');assert sr==48000
 ids={'hrc':'9AkVxjDu1zU','six':'NBAhZmsKqOQ','repair':'FNOFebNStPI','coke':'EPMO5qnh4B4','ad':'lG1aZQ15V5E'}
 desc={'P01':'Dây chuyền cán, cuộn thành phẩm và kho','P02':'Phôi nóng đi qua cụm trục cán','P03':'Thép cuộn cán nóng, vận chuyển cuộn trong xưởng','P03-after':'Kho thép thành phẩm','P04':'Dây chuyền, hạ tầng nhà máy','P04-after':'Các giá cán trong xưởng','P05':'Cán thép và cuộn thép','P05-after':'Thép chờ trong kho','flow':'Vật liệu nóng qua dây chuyền và ra cuộn','P06':'Lò luyện cốc và nguyên liệu nóng','P07':'Công nhân thao tác tại lò luyện cốc','P08':'Kiểm tra và đo tấm đồng','P09':'Xử lý và di chuyển cuộn thép','P09-after':'Cẩu và vận chuyển cuộn thép'}
 montage=[]
 for k,clips in shots.items():
  start=cur=slots[k]['fromFrame']
  for i,(src,t,n) in enumerate(clips):
   file=P/(k+'_'+str(i)+'.mp4');b=mini(file);m=a[cur:cur+n];assert len(b)==n
   difference=np.abs(m.astype('int16')-b).mean(axis=(1,2)).max();assert difference<1.2,(k,i,difference)
   mid=n//2
   # Sample the original at the same output frame without the owl; compare only the central action.
   filt='fps=30,select=eq(n\\,'+str(mid)+'),'+filters(src)+',scale=80:45:flags=area'
   orig=np.frombuffer(raw(['-ss',t,'-i',source[src],'-an','-vf',filt,'-frames:v',1,'-pix_fmt','gray','-f','rawvideo','-']),np.uint8).reshape(45,80)
   corr=float(np.corrcoef(orig[4:38,7:74].flatten(),m[mid,4:38,7:74].flatten())[0,1]);assert corr>.90,(k,i,corr)
   mot=np.abs(m[6:,5:40,5:74].astype('int16')-m[:-6,5:40,5:74]).mean(axis=(1,2));assert mot.max()>.32,(k,i)
   report.append(dict(section=k,start=cur,frames=n,url='https://www.youtube.com/watch?v='+ids[src],sourceSecond=t,correlation=round(corr,4),peakMotion=round(float(mot.max()),2)))
   cur+=n;dur+=n;files.append((file,n))
  aa.append(wav[start*1600:cur*1600]);ranges.append((start,cur,desc[k],list(dict.fromkeys(ids[v[0]] for v in clips))))
 assert dur==3510
 cap=cv2.VideoCapture(str(V));assert cap.get(3)==1920 and cap.get(4)==1080 and abs(cap.get(5)-30)<.0001
 for f in [1730,1770,1800]+[q['start']+q['frames']//2 for q in report]:
  cap.set(1,f);ok,fr=cap.read();assert ok
  if f==1770:cv2.imwrite(str(Q/'00-59.jpg'),fr)
  montage.append((tc(f),cv2.cvtColor(cv2.resize(fr,(234,132)),cv2.COLOR_BGR2RGB)))
 for i in range(0,len(montage),20):
  part=montage[i:i+20];im=Image.new('RGB',(952,153*((len(part)+3)//4)));d=ImageDraw.Draw(im)
  for j,(label,pic) in enumerate(part):
   x=j%4*238;y=j//4*153;im.paste(Image.fromarray(pic),(x,y));d.text((x,y+132),label,fill='white')
  im.save(Q/f'master-{i}.jpg')
 cap.release()
 log=sp.run([F,'-hide_banner','-nostats','-i',str(V),'-vn','-af','loudnorm=I=-16:TP=-4:LRA=8:print_format=json','-f','null','-'],capture_output=True,check=True).stderr.decode('utf8','replace');audio=json.loads(re.search(r'\{\s*"input_i".*?\}',log,re.S)[0]);assert float(audio['input_tp'])<=-4 and -17.5<float(audio['input_i'])<-15
 write(Q/'verified.json',dict(total=len(a),realFrames=dur,audio=audio,verified=report,sha256=hashlib.sha256(V.read_bytes()).hexdigest()))
 (B/'Moc-canh-quay.md').write_text('# Cảnh quay Hòa Phát trong bản 09:45\n\n3.510 khung hình ở 30 fps = 01:57, đúng 20%. Mốc cuối không tính vào đoạn. Tư liệu sản xuất không phải chứng cứ về giá giao dịch hoặc sản lượng tại ngày ghi hình.\n\n| Vào | Ra | Cảnh | Phim nguồn |\n|---|---|---|---|\n'+'\n'.join(f'| {tc(st)} | {tc(en)} | {d} | '+', '.join(f'[Video {i+1}](https://www.youtube.com/watch?v={url})' for i,url in enumerate(urls))+' |' for st,en,d,urls in ranges)+'\n\nCác nguồn gồm kênh Tập đoàn Hòa Phát, Thép Hòa Phát Dung Quất và phim doanh nghiệp do Adamo Studio giới thiệu. Bản xem tại máy; chưa xác nhận quyền đăng lại công khai.','utf8')
 cat(files,B/'trich-hinh.mp4');w=np.concatenate(aa);assert len(w)==3510*1600;wavfile.write(Q/'trich.wav',sr,w)
 ff('-i',B/'trich-hinh.mp4','-i',Q/'trich.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-16:TP=-4.8:LRA=8','-ar',48000,'-c:a','aac','-b:a','192k','-movflags','+faststart',B/'Hoa-Phat-chi-canh-quay-01m57.mp4')
 # A short excerpt of the delivered master makes the disputed moment immediately accessible.
 ff('-ss',53.64,'-i',V,'-t',11.16,'-map','0:v','-map','0:a','-c:v','libx264','-preset','veryfast','-crf',17,'-c:a','aac','-b:a','192k','-movflags','+faststart',B/'Kiem-tra-00m59.mp4')
 print(len(a),dur,len(report),audio['input_i'],audio['input_tp'],flush=True)
if __name__=='__main__':main()

