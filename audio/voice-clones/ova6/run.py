"""Enroll the OVA-6 reference in VieNeu-TTS; reload its saved preset for new speech."""
import argparse
import hashlib
import json
import time
from importlib.metadata import version
from pathlib import Path

import numpy as np
import soundfile as sf
from vieneu import Vieneu

ROOT = Path(__file__).resolve().parent
VOICE = 'ova6-reference-local'
DEFAULT_TEXT = (
    'Một cửa hàng đông khách chưa chắc đã có lời. '
    'Tiền thuê, tiền điện và tiền công vẫn phải trả mỗi ngày. '
    'Vậy điều gì khiến khách quay lại? Giá rẻ chỉ là một phần. '
    'Sự tận tâm mới là thứ giúp một cửa hàng đi đường dài.'
)

def write(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf-8')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--text', default=DEFAULT_TEXT)
    p.add_argument('--output', type=Path, default=ROOT/'sample-new.wav')
    args=p.parse_args()
    if not args.text.strip() or args.output.suffix.lower()!='.wav' or args.output.exists():
        p.error('Nonempty text and a new WAV output path are required')
    started=time.perf_counter()
    print('Loading VieNeu',version('vieneu'),'v3turbo ONNX fp32 CPU',flush=True)
    tts=Vieneu(mode='v3turbo',device='cpu',backend='onnx',precision='fp32',threads=4)
    preset_path=ROOT/'voice-preset.json'
    if not preset_path.exists():
        clean=ROOT/'reference-denoised.wav'
        if not clean.exists():
            print('Denoising mixed reference (not guaranteed isolated speech)',flush=True)
            tts.denoise(str(ROOT/'reference-mixed.wav'),out_path=str(clean))
        print('Encoding reference speaker and codes',flush=True)
        tts.add_voice(VOICE,clean,denoise=False)
        encoded=tts.get_preset_voice(VOICE)
        profile={'voice':VOICE,'model':'v3turbo','sdkVersion':version('vieneu'),'backend':'onnx','precision':'fp32',
                 'reference':'reference-denoised.wav','referenceSHA256':hashlib.sha256(clean.read_bytes()).hexdigest(),
                 'preset':{'speaker_emb':np.asarray(encoded['speaker_emb'],np.float32).tolist(),'codes':np.asarray(encoded['codes'],np.int64).tolist()},
                 'status':'enrolled; subjective similarity pending listening; zero-shot conditioning, not weight training'}
        pending=preset_path.with_suffix('.partial');write(pending,profile);pending.replace(preset_path)
    profile=json.loads(preset_path.read_text(encoding='utf-8'))
    voice={'speaker_emb':np.asarray(profile['preset']['speaker_emb'],np.float32),'codes':np.asarray(profile['preset']['codes'],np.int64)}
    print('Synthesizing NEW speech from stored preset',flush=True)
    audio=tts.infer(args.text,voice=voice,max_chars=160,seed=42)
    a=np.asarray(audio)
    if not a.size or not np.isfinite(a).all() or float(np.max(np.abs(a)))<.005:
        raise RuntimeError('Invalid/empty synthesized audio')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    tts.save(audio,str(args.output))
    samples,sr=sf.read(args.output)
    write(args.output.with_suffix('.json'),{'voice':VOICE,'text':args.text,'sdkVersion':version('vieneu'),
          'model':'v3turbo','backend':'onnx','precision':'fp32','seed':42,'maxChars':160,'sampleRate':sr,
          'durationSeconds':len(samples)/sr,'peak':float(np.max(np.abs(samples))),'wallSeconds':time.perf_counter()-started,
          'sha256':hashlib.sha256(args.output.read_bytes()).hexdigest(),'presetSHA256':hashlib.sha256(preset_path.read_bytes()).hexdigest(),
          'review':'Synthesis and signal checked; no subjective similarity or user approval claimed.'})
    print('SAVED',str(args.output),len(samples)/sr,'seconds',flush=True)

if __name__=='__main__':main()
