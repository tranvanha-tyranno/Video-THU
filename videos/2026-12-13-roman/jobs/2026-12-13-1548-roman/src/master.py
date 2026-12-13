from pathlib import Path
import subprocess as sp,json,sys,hashlib,numpy as np,cv2
import imageio_ffmpeg as ff
from scipy.signal import correlate
B=Path(__file__).resolve().parents[1];F=ff.get_ffmpeg_exe();R=B.parents[3];Pr=R/'workflows/reference-video/cinematic/node_modules/@remotion/compositor-win32-x64-msvc/ffprobe.exe'
video=B/'renders/roman-hq.mp4';out=B/'renders/master.mp4';pcm=B/'audio/master.wav'
def run(args,**opts):return sp.run([str(x) for x in args],check=True,**opts)
run([F,'-loglevel','error','-y','-i',video,'-i',pcm,'-map','0:v','-map','1:a','-c:v','copy','-af','volume=-0.34dB','-c:a','aac','-b:a','256k','-ar','48000','-t','60','-metadata','title=Vì sao NASA muốn “tắt” một ngôi sao?','-movflags','+faststart',out]);
probe=json.loads(sp.check_output([str(Pr),'-v','error','-show_streams','-show_format','-of','json',str(out)]));(B/'logs/probe.json').write_text(json.dumps(probe,ensure_ascii=False,indent=2),'utf8');v,a=probe['streams'];assert v['nb_frames']=='1800' and v['width']==1080 and v['height']==2160 and v['avg_frame_rate']=='30/1' and v['pix_fmt']=='yuv420p';assert abs(float(a['duration'])-60)<.002 and float(v['duration'])==60
raw=out.read_bytes();assert raw.index(b'moov')<raw.index(b'mdat');print('MP4',out,len(raw),probe['format']['duration'],flush=True)
r=run([F,'-v','info','-xerror','-nostats','-i',out,'-af','loudnorm=I=-16:TP=-4.8:LRA=8:print_format=json','-f','null','-'],capture_output=True);t=r.stderr.decode('utf8',errors='replace');loud=json.loads(t[t.rindex('{'):t.rindex('}')+1]);print(loud,flush=True)
def mono(p):return np.frombuffer(sp.check_output([F,'-loglevel','error','-i',str(p),'-vn','-ar','16000','-ac','1','-f','f32le','-']),np.float32)[:960000]
x,y=mono(pcm),mono(out);corr=float(np.corrcoef(x,y)[0,1]);lag=int(np.argmax(correlate(x,y,'full','fft'))-len(y)+1);print('sound',corr,lag,flush=True);assert abs(lag)<32 and corr>.988
report=dict(sha256=hashlib.sha256(raw).hexdigest(),faststart=True,loudnorm=loud,seconds=float(v['duration']),pcm_correlation=corr,lag_samples_16khz=lag);(B/'logs/master.json').write_text(json.dumps(report,indent=2),'utf8');assert float(loud['input_tp'])<=-4 and abs(float(loud['input_i'])+16)<.6
run([sys.executable,B/'src/review.py',out]);run([sys.executable,B/'src/asr.py',out])

