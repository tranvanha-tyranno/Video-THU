"""Actual-frame review sheets and decode/audio delivery checks, not aesthetic approval."""
import argparse,json,subprocess,hashlib,re,shutil,time
from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps
import imageio_ffmpeg
ROOT=Path(__file__).resolve().parents[2]
BATCH=ROOT/'videos/2026-11-23-vingroup-75-ty/r09-documentary-film'
FF=imageio_ffmpeg.get_ffmpeg_exe()
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def sheet(video,out,times,columns=4,width=400):
    cap=cv2.VideoCapture(str(video));font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',17);height=round(width*9/16);rows=(len(times)+columns-1)//columns;canvas=Image.new('RGB',(columns*width,rows*(height+27)),'#20272f');draw=ImageDraw.Draw(canvas)
    for i,t in enumerate(times):
        cap.set(cv2.CAP_PROP_POS_MSEC,t*1000);ok,frame=cap.read()
        if not ok:raise RuntimeError(f'Decode at {t}: {video}')
        im=Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB));im=ImageOps.fit(im,(width,height));x=i%columns*width;y=i//columns*(height+27);canvas.paste(im,(x,y+27));draw.text((x+8,y+4),f'{t:.2f}s',font=font,fill='white')
    cap.release();canvas.save(out,quality=92)
def proofs():
    for p in (BATCH/'renders').glob('proof-n*.mp4'):
        cap=cv2.VideoCapture(str(p));seconds=cap.get(cv2.CAP_PROP_FRAME_COUNT)/cap.get(cv2.CAP_PROP_FPS);cap.release();times=list(np.arange(.05,seconds-.05,.5));sheet(p,BATCH/'review'/(p.stem+'-dense.jpg'),times,width=384)
    print('PROOF SHEETS READY',flush=True)
def final():
    plan=json.loads((BATCH/'timeline.json').read_text(encoding='utf-8'));video=BATCH/'exports/Vingroup-r09-16x9.mp4'
    probe=cv2.VideoCapture(str(video));w=int(probe.get(cv2.CAP_PROP_FRAME_WIDTH));h=int(probe.get(cv2.CAP_PROP_FRAME_HEIGHT));fps=probe.get(cv2.CAP_PROP_FPS);expected=plan['durationFrames'];probe.release()
    started=time.perf_counter();cmd=[FF,'-v','error','-i',str(video),'-map','0:v:0','-an','-progress','pipe:1','-f','null','-'];run=subprocess.run(cmd,capture_output=True,text=True,check=True);frames=int(re.findall(r'^frame=(\d+)',run.stdout,re.M)[-1]);duration=frames/fps
    loud=[]
    for mono in (False,True):
        cmd=[FF,'-hide_banner','-nostats','-i',str(video)]+(['-ac','1'] if mono else [])+['-af','ebur128=peak=true','-f','null','-'];r=subprocess.run(cmd,capture_output=True,text=True,check=True);summary=r.stderr.rsplit('Summary:',1)[-1];(BATCH/'qa'/('loudness-mono.txt' if mono else 'loudness-stereo.txt')).write_text(summary,encoding='utf-8');i=float(re.search(r'I:\s+(-?[\d.]+) LUFS',summary)[1]);peak=float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',summary)[1]);loud.append(dict(mono=mono,integratedLUFS=i,truePeakDBFS=peak))
    assert (w,h)==(1920,1080) and fps==30 and frames==expected and duration<600,(w,h,fps,frames,expected,duration)
    assert loud[0]['truePeakDBFS']<-4 and -17<loud[0]['integratedLUFS']<-15,loud
    for s in plan['scenes']:
        times=[s['start']+s['duration']*x for x in (.08,.3,.55,.8,.96)];sheet(video,BATCH/'review'/('final-'+s['id']+'.jpg'),times,columns=5,width=384)
    sheet(video,BATCH/'review/final-overview.jpg',[s['start']+s['duration']*.55 for s in plan['scenes']],columns=4,width=480)
    report=dict(path=str(video),sha256=sha(video),width=w,height=h,fps=fps,decodedFrames=frames,duration=duration,decodeWallSeconds=time.perf_counter()-started,audio=loud,sceneCount=len(plan['scenes']),poseCount=len({p['pose'] for s in plan['scenes'] for p in s['poses']}),voice='ova6-reference-local',fullContinuousAVReview=False,userApproval='pending',note='Decode, loudness, ASR and sampled-image checks do not establish aesthetic approval or continuous listening.')
    save(BATCH/'qa/final-technical.json',report);print(json.dumps(report,ensure_ascii=False),flush=True)
def export():
    p=BATCH/'renders/picture-full.mp4';out=BATCH/'exports/Vingroup-r09-16x9.mp4';out.parent.mkdir(parents=True,exist_ok=True)
    probe=subprocess.run([FF,'-hide_banner','-i',str(p)],capture_output=True,text=True);stream=next(line for line in probe.stderr.splitlines() if 'Video:' in line);(BATCH/'qa/picture-stream.txt').write_text(stream,encoding='utf-8')
    # Derive conversion from the actual stream, not an earlier batch's metadata.
    if 'yuvj420p' in stream and 'bt470bg' in stream:vf='scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1'
    elif 'yuv420p' in stream and 'bt709' in stream:vf='format=yuv420p,setsar=1'
    else:raise RuntimeError('Inspect new render color metadata before conversion: '+stream)
    subprocess.run([FF,'-v','error','-y','-i',str(p),'-i',str(BATCH/'audio/final-mix.wav'),'-map','0:v:0','-map','1:a:0','-vf',vf,'-c:v','libx264','-preset','medium','-crf','18','-r','30','-video_track_timescale','90000','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-shortest',str(out)],check=True)
    print('EXPORTED',out,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('stage',choices=['proofs','export','final']);globals()[p.parse_args().stage]()
