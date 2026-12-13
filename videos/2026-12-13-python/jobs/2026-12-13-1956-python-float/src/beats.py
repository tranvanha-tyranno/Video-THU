from pathlib import Path
import json,librosa,numpy as np
from scipy import signal,ndimage
B=Path(__file__).resolve().parents[1];S=22050
x,_=librosa.load(B/'assets/1168.mp3',sr=S);print(len(x)/S,flush=True)
bpm,beats=librosa.beat.beat_track(y=x,sr=S,units='time',hop_length=256)
print(bpm,beats[:16],beats[-3:],flush=True)
low=signal.sosfilt(signal.butter(5,120,fs=S,output='sos'),x)
energy=np.sqrt(ndimage.uniform_filter1d(low**2,int(.04*S)).clip(0))
step=np.median(np.diff(beats));strong=signal.find_peaks(energy,distance=int(S*step*.65),prominence=np.percentile(energy,85)*.65)[0]
bt=np.asarray(beats);onsets=strong/S
print('strong',len(strong),onsets[:22],flush=True)
period=np.polyfit(np.arange(len(bt)),bt,1);spb=60/round(60/period[0]);print('fit',period,spb,flush=True)
if abs(60/spb-60/period[0])>.15:spb=period[0]
wrap=lambda a: (a+spb*.5)%spb-spb*.5
phase=float(np.angle(np.exp(2j*np.pi*onsets/spb).mean())*spb/(2*np.pi)); offset=float(np.median(wrap(phase-bt)))
key=np.array([0,53,90,166,203,262,342,483,539,653,698,813,918,985,1070,1125,1207,1335,1449,1549,1657,1762,1877,2007,2117,2205,2295,2392,2421,2509,2573,2641,2734,2777,2856,2985,3077,3257,3296,3433,3558])/30
w=np.array([3 if i in [90,166,203,342,483,813,985,1207,1549,2117,2392,2509,2641,3077,3296,3433,3558] else 1 for i in np.rint(key*30)])
opts=np.arange(0,spb,.001);errs=wrap(key[:,None]+opts[None,:]-phase);score=np.average(np.abs(errs),weights=w,axis=0)
trim=round(float(opts[score.argmin()]),3);t=trim+np.arange(16)*spb;print('tempo/phase/grid shift/trim',60/spb,phase,offset,trim,flush=True)
data=dict(bpm=60/spb,librosa_bpm=float(np.ravel(bpm)[0]),kick_phase_s=phase,grid_shift_ms=round(offset*1000,2),trim_s=trim,duration_s=len(x)/S,errors_ms={str(round(i*30)):round(float(wrap(i+trim-phase))*1000,2)for i in key},beats_s=list(np.arange(phase-trim,120,spb)),plot_energy=energy[:int(S*10):int(S*.005)].tolist(),plot_sr=S/int(S*.005))
(B/'logs/beat-grid.json').write_text(json.dumps(data,indent=2))
