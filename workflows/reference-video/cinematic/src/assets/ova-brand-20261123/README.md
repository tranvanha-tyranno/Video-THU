# OVA asset preparation — 23 November 2026

Asset preparation for the authorized Vingroup r02 upgrade. Original source files are retained byte-for-byte in `originals/`; see `manifest.json` for source paths and SHA-256 hashes.

- `cu-den-canonical-transparent.png`: new supplied gold-ring owl, original 900 × 900 canvas, transparent exterior with estimated lantern-glow alpha. Use this instead of the older black-eye sprite.
- `cu-den-canonical-transparent-tight.png`: same pixels, cropped to visible alpha bounds; placement offset is recorded in the manifest.
- `ova-logo-source-crop.png`: untouched native 155 × 137 source crop from the scene reference, box `[1695, 790, 1850, 927)` on its 1920 × 1080 canvas.
- `ova-logo-source-crop-transparent.png`: dark-background removal derivative. Retained cyan pixels keep their source RGB values. This is a source crop derivative, not an original logo master or trademark-verified asset. JPEG edges and limited source resolution remain visible at enlargement.
- `fonts/baloo2/`: official Google Fonts variable font, local static Bold 700 and ExtraBold 800 instances, OFL and upstream metadata.
- `fonts/montserrat/`: official Google Fonts upright variable font, local static Black 900 instance, OFL and upstream metadata.
- `qa/contact-sheet-cream-navy.png`: assets composited on cream and navy; includes native and enlarged logo plus Vietnamese font samples.
- `prepare_assets.py`: reproducible OpenCV/Pillow boundary masking and fontTools instancing. Download URLs are pinned to Google Fonts repository commits. Requires Python, Pillow, NumPy, OpenCV and fontTools.

The owl's glow is recovered from flattened source colors, so its transparency is an estimate rather than an original layered master. White eyes and gold rings are preserved. Source image ownership and redistribution rights have not been independently verified; font OFLs do not license the supplied artwork. Existing Be Vietnam Pro files are unchanged.

No thumbnail, footage, film, content, AGENTS or production-workflow changes are part of this asset package. The supplied document is retained as reference. Later thumbnail photography and three 1280 × 720 options belong to the parent task.
