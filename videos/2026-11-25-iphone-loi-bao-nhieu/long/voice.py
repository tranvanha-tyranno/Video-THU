from pathlib import Path
import hashlib
import json
import os
import sys

import numpy as np
import soundfile as sf

BATCH = Path(__file__).resolve().parent
ROOT = BATCH.parents[2]
os.environ["HF_HOME"] = str(ROOT / ".cache/vieneu-models")
os.environ["HF_HUB_OFFLINE"] = "1"

from vieneu import Vieneu

preset_file = ROOT / "audio/voice-clones/ova6/voice-preset.json"
preset_bytes = preset_file.read_bytes()
preset = json.loads(preset_bytes)["preset"]
speaker = {
    "speaker_emb": np.array(preset["speaker_emb"], np.float32),
    "codes": np.array(preset["codes"], np.int64),
}
model = None
scenes = json.loads((BATCH / "script.json").read_text("utf-8-sig"))
shard = int(sys.argv[1]) if len(sys.argv)>1 else 0
workers = int(sys.argv[2]) if len(sys.argv)>2 else 1
for index, scene in enumerate(scenes):
    if index % workers != shard:
        continue
    for beat in scene["beats"]:
        spoken = beat["spoken"]
        name = hashlib.sha256(preset_bytes + spoken.encode()).hexdigest()[:16] + ".wav"
        path = BATCH / "takes" / name
        if not path.exists():
            if model is None:
                model = Vieneu(mode="v3turbo", device="cpu", backend="onnx", precision="fp32", threads=3)
            signal = model.infer(spoken, voice=speaker, seed=42, max_chars=210)
            assert np.isfinite(signal).all() and np.max(np.abs(signal)) > 0.005
            model.save(signal, str(path))
        info = sf.info(path)
        assert info.samplerate == 48000 and info.channels == 1
        beat.update(file=name, samples=info.frames)
    (BATCH/"takes"/(scene["id"]+".json")).write_text(json.dumps(scene,ensure_ascii=False,indent=2),"utf8")
    print(scene["id"], round(sum(t["samples"] for t in scene["beats"]) / 48000,2), flush=True)

