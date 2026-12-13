from pathlib import Path
import subprocess as sp, numpy as np,json,math,shutil
from scipy.io import wavfile
from scipy import signal,ndimage
from imageio_ffmpeg import get_ffmpeg_exe
B=Path(__file__).resolve().parents[1];A=B/'assets';P=B/'.renders/public';F=get_ffmpeg_exe();S=48000;N=S*60
lines=json.loads((B/'timeline.json').read_text('utf8'));url=json.loads((A/'downloads.json').read_text('utf8'))
def read(k):
 return np.frombuffer(sp.check_output([F,'-v','error','-i',str(A/f'{k}.mp3'),'-ar',str(S),'-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
def db(x):return round(20*np.log10(max(x,1e-10)),2)
def band(a,hz,typ,order=2):return signal.sosfilt(signal.butter(order,hz,btype=typ,fs=S,output='sos'),a,axis=0).astype('f')
def fade(a,attack=.012,release=.08):
 a=a.copy();n=min(len(a)//2,round(S*attack));m=min(len(a)//2,round(S*release));a[:n]*=np.sin(np.linspace(0,np.pi/2,n)).reshape(-1,1)**2;a[-m:]*=np.cos(np.linspace(0,np.pi/2,m)).reshape(-1,1)**2;return a
sr,v=wavfile.read(B/'audio/vo.wav');assert sr==S and len(v)==N
v=band((v.astype('f')/32768)[:,None],82,'highpass');v+=.10*band(v,[1800,4100],'bandpass');v=np.tanh(v*1.27)*.80
rms=np.sqrt((v.reshape(-1,480)**2).mean(1));env=ndimage.gaussian_filter1d(ndimage.maximum_filter1d(np.clip((rms-.012)*26,0,1),size=22),5);duck=np.interp(np.arange(N),np.arange(len(env))*480,1-.40*env).astype('f')
m=read(184)[0:N];assert len(m)==N
m=band(m,42,'highpass');m-=.36*band(m,[500,4200],'bandpass');m*=.034/m.std();m*=duck[:,None];clock=np.arange(N)/1600
m*=np.interp(clock,[0,20,41,52,72,95,165,178,221,235,300,405,447,544,790,811,972,1035,1085,1127,1141,1295,1377,1381,1413,1434,1520,1610,1647,1735,1784,1799],[.47,.86,.89,.17,.74,.97,.79,1.2,.63,.4,.89,1,.93,.91,1,1.15,.94,1,.83,.13,.9,1.14,1,0,0,.58,.84,.78,1.12,1.27,1.4,.01])[:,None];m=fade(m,.09,.56)
# Cues are keyed to the first action, with trim, duration, peak in dBFS, and stereo balance.
plan=[(0,3057,.22,2.4,-15,0,'Ngôi sao bừng sáng'),(26,3114,.14,.80,-17,.2,'Đĩa tối trượt vào'),(44,900,.12,.26,-15,0,'Đĩa che khóa tâm'),(57,3108,.10,1.04,-20,.32,'Chấm vàng đầu tiên'),(80,164,.19,.66,-22,-.3,'Đổi góc qua đèn xe'),(107,3108,.08,.95,-21,.3,'Đốm sáng bay ngang đèn'),(172,900,.125,.27,-14,-.3,'Bật công tắc đèn pha'),(176,3057,.29,1.37,-18,-.11,'Quầng đèn nở'),(227,164,.13,1.10,-17,-.21,'Đưa tấm che lên'),(251,901,.12,.26,-17,0,'Đĩa dừng'),(263,3108,.07,1.63,-16,.3,'Đom đóm hiện rõ'),(312,890,.22,.98,-17,.23,'Đốm sáng thành hành tinh'),(360,3114,.16,1.02,-20,-.15,'Quầng sao lấn ánh hành tinh'),(408,900,.138,.33,-16,0,'Chuyển sang ảnh thiết bị'),(447,200,.09,2.30,-26,.09,'Nền cơ khí của cảnh lắp ráp'),(489,901,.105,.29,-19,.2,'Vỏ quang học tách ra'),(534,200,.12,1.84,-18,.1,'Cụm bạc trượt vào khung'),(582,900,.130,.31,-16,.13,'Khóa vào đế'),(601,890,.235,.9,-21,-.18,'Chùm sáng chạy vào hệ quang'),(645,901,.15,.27,-17,0,'Đưa tấm chắn tới trục quang'),(715,164,.23,1.36,-21,.13,'Ánh sáng lan qua mép'),(761,3108,.14,.90,-22,.26,'Đốm nhiễu bừng lên'),(801,3114,.14,.89,-17,.22,'Cắt tới cặp gương'),(833,900,.125,.2,-19,-.25,'Gương thứ nhất'),(848,901,.135,.28,-19,.27,'Gương thứ hai'),(881,3180,.11,1.97,-19,-.16,'Các chốt dịch chuyển'),(916,200,.67,.87,-21,.15,'Chốt đẩy nâng gương'),(947,890,.24,.90,-21,.18,'Mặt gương uốn'),(996,3114,.14,.74,-20,-.2,'Từ mặt gương sang mặt sóng'),(1055,164,.18,1.12,-21,0,'Hai sóng chồng lên nhau'),(1091,900,.14,.22,-20,0,'Vùng tối hình thành'),(1136,890,.23,.84,-17,0,'Vào ảnh quan sát thật'),(1243,901,.17,.28,-23,0,'Ngày công bố hiện rõ'),(1282,3108,.13,1.22,-20,0,'Hiện bằng chứng'),(1343,3057,.26,.83,-18,0,'Chưa tới một phần triệu'),(1380,900,.128,.16,-14,0,'Ngắt nhạc ở câu hỏi'),(1435,901,.14,.32,-20,0,'Đặt hai ảnh cạnh nhau'),(1537,3180,.56,1.24,-24,0,'Phép thử trên sao sáng'),(1621,3114,.16,.83,-17,.18,'Chuyển sang hệ sao minh họa'),(1671,3108,.08,1.52,-17,.3,'Chấm vàng trở lại'),(1705,164,.15,1.35,-17,.1,'Đến gần hành tinh'),(1751,3057,.20,1.52,-16,0,'Lộ bầu khí quyển'),(1761,3108,.08,1.26,-19,.1,'Dư âm của đom đóm')]
fx=np.zeros_like(m);cs=[];pool={}
for frame,k,offset,length,pk,pan,action in plan:
 if k not in pool:pool[k]=read(k)
 start=frame*1600;y=pool[k][round(offset*S):round((offset+length)*S)][:N-start];y=fade(y,.002 if k in [900,901] else .013,min(.28,length*.34));y*=np.sqrt([1-pan,1+pan]);y*=10**(pk/20)/abs(y).max();fx[start:start+len(y)]+=y
 cs.append(dict(frame=frame,time=round(frame/30,4),end=round((start+len(y))/S,4),source=f'{k}.mp3',url=url[f'{k}.mp3'],trim=offset,peak_dbfs=pk,pan=pan,action=action,words=next(l['text'] for l in lines if l['start']<=frame<l['end']),license='Mixkit Sound Effects Free License'))
(B/'src/cues.json').write_text(json.dumps(cs,ensure_ascii=False,indent=2),'utf8')
a=fx+m+v
for key,x in [('voice',v),('music',m),('sfx',fx),('mix',a)]:
 print(key,len(x)/S,db(x.std()),db(abs(x).max()));wavfile.write(B/f'audio/{key}.wav',S,x.astype('f'))
args=[F,'-hide_banner','-nostats','-y','-i',str(B/'audio/mix.wav'),'-af'];norm='loudnorm=I=-16:TP=-4.85:LRA=8:print_format=json'
r=sp.run(args+[norm,'-f','null','-'],capture_output=True,check=True);j=r.stderr.decode('utf8',errors='replace');data=json.loads(j[j.rindex('{'):j.rindex('}')+1]);print(data);(B/'logs/loudnorm-mix.json').write_text(json.dumps(data,indent=2))
params=norm+':measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}:linear=true'.format(**data)
r=sp.run(args+[params,'-ar','48000','-c:a','pcm_s24le',str(P/'sound.wav')],capture_output=True,check=True);(B/'logs/loudnorm-pcm.log').write_bytes(r.stderr);shutil.copyfile(P/'sound.wav',B/'audio/master.wav');print(r.stderr.decode('utf8',errors='replace')[-420:])

