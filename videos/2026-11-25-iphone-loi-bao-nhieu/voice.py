from pathlib import Path
import hashlib
import json
import os

import numpy as np
import soundfile as sf

BATCH = Path(__file__).resolve().parent
ROOT = BATCH.parents[1]
os.environ["HF_HOME"] = str(ROOT / ".cache/vieneu-models")
os.environ["HF_HUB_OFFLINE"] = "1"

from vieneu import Vieneu

preset_file = ROOT / "audio/voice-clones/ova6/voice-preset.json"
preset = json.loads(preset_file.read_text("utf8"))["preset"]
speaker = {
    "speaker_emb": np.array(preset["speaker_emb"], np.float32),
    "codes": np.array(preset["codes"], np.int64),
}
model = None
scenes = json.loads((BATCH / "script.json").read_text("utf-8-sig"))
for scene in scenes:
    takes = []
    for caption, spoken, action, *footage in scene.pop("beats"):
        digest = hashlib.sha256(preset_file.read_bytes() + spoken.encode()).hexdigest()[:16]
        name = digest + ".wav"
        path = BATCH / "takes" / name
        if not path.exists():
            if model is None:
                model = Vieneu(mode="v3turbo", device="cpu", backend="onnx", precision="fp32", threads=4)
            signal = model.infer(spoken, voice=speaker, seed=42, max_chars=210)
            assert np.isfinite(signal).all() and np.max(np.abs(signal)) > 0.005
            model.save(signal, str(path))
        info = sf.info(path)
        assert info.samplerate == 48000 and info.channels == 1
        takes.append(dict(caption=caption, spoken=spoken, action=action, footage=footage[0] if footage else None, file=name, samples=info.frames))
    scene["takes"] = takes
    print(scene["id"], [round(t["samples"] / 48000, 2) for t in takes], flush=True)
(BATCH / "takes.json").write_text(json.dumps(scenes, ensure_ascii=False, indent=2), "utf8")
for key, name in [("caption", "loi-goc"), ("spoken", "loi-phien-am")]:
    (BATCH / (name + ".txt")).write_text("\n\n".join(" ".join(t[key] for t in s["takes"]) for s in scenes), "utf8")

