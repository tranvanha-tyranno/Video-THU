# Samsung — production record and reproduction

The user authorized the full local video on 24/11/2026 after saving the mandatory brief. Output is 16:9 only, 1920×1080/30fps. Current native timeline: 528.466667 seconds, 15,854 frames. No paid API or publication.

## Inputs

- `content.json`, `script.txt`, `editorial-map.json`: final retained narration and editorial record. Original longer script/takes retained under review/audio; supplementary s07/s27 omitted to meet 8–9 minutes without stretching.
- `audio/s??.wav` and receipts: native local VieNeu OVA6 takes, text/preset hashes, SDK/model/seed. No claim of subjective voice approval.
- `timeline.json`: actual ASR-derived word timings and neighboring interpolation; these are not phoneme-verified timestamps.
- `assets/originals/`, `assets/media-manifest.json`: downloaded original media and derivative crop/filter settings, source/license URLs. Selected generic footage is labeled illustrative, not Samsung facilities/transactions.
- Original financial PDFs and SHA-256 checks under research; source-cell verification in qa/source-values.json and independent review.
- `assets/evidence.json` plus public evidence crops: actual report excerpts/box coordinates; source p10 MX/NW attribution repaired before TTS.
- Public owl sprites/fonts copied from project assets. The 18 supplied poses are source images, not a claim of newly generated animation assets.

## Reproduce from this archived timeline

From repository root:

```powershell
python -X utf8 workflows/reference-video/samsung_sound.py
node workflows/reference-video/cinematic/scripts/render-samsung-film.mjs full --concurrency 4
python -X utf8 workflows/reference-video/samsung_delivery.py mux
python -X utf8 workflows/reference-video/samsung_delivery.py qa
```

`render-samsung-film.mjs` enforces landscape format. It creates an isolated public bundle, not the full unrelated public tree. `--bundle-name repair-bundle` isolates bounded repairs from an active render; `repair --scenes s17` or `range --from <frame> --to <frame> --name <name>` can produce an exact 1080p frame range. Source copies and repair/concat receipts accompany the delivered revision when used.

The public folder contains final mixed narration/music/SFX, not standalone Mixkit stock files. Runtime stock stays local; do not redistribute raw music/SFX as a template or register it with Content ID.

## Review limits

Read review/facts-independent.md and review/visual-independent.md for observed scope, findings and repairs. Sampling strips/contact sheets and ASR do not establish continuous AV listening or user aesthetic approval. Reports must distinguish technical validation from user acceptance. Delivery is for review; there is no authorization to upload or publish.

## Delivered revision, 24/11/2026

The final master uses bounded repairs documented in qa/bounded-repair.json, then the v03 audio mix. Final SHA and actual encoded checks: qa/final-qa.json. Full report: qa/FINAL-QA.md. Three final overview sheets, four seam sheets and final-sound-action-proof.jpg record actual encoded samples; no continuous AV listening or aesthetic approval is claimed. The original picture and source files remain preserved.

The original storyboard action labels are broad editorial planning. Later scene-specific action times in the current renderer and audio/sound-cues.json are authoritative for purchase, s17 visible deliveries, probe/route, qualification and finite product slots. Do not revert these to the original generic cue labels.
