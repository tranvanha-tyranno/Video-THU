# Actual r03 export verification

Status: exported locally, technically checked and sampled visually; **pending user feedback**. r02 remains rejected. No publishing, new TTS, new paid generation or post-synthesis speed change.

## Export results

| File | Dimensions | Runtime | Decoded frames | MP4 loudness | True peak |
|---|---|---|---|---|---|
| Vingroup-r03-ro-co-che-16x9.mp4 |1920×1080|440.2s|13206 at30fps|−16.08LUFS|−5.28dBTP|
| Vingroup-r03-ro-co-che-1x1.mp4 |1080×1080|440.2s|13206 at30fps|−16.08LUFS|−5.28dBTP|

Both entire video/audio streams decoded without an FFmpeg error. Actual first mascot crop matches the canonical gold-ring-eye Cú Đèn in inspected images;150eroded opaque sample points maintain agreement1.0 on every decoded frame in both outputs. This tests continuity against the inspected first crop, not an independent identity classifier. Exact source mix SHA-256 remains bfab8519334721372fc3084fd0b11689b06e1216b6b96ffc8abc96b2bb1a3dc8, as recorded in audio/preserved-take.json; export AAC is lossy encoding of that unchanged WAV.

Master render walls:513.65s main/concurrency4 and510.771s square/concurrency2, concurrently on the same machine. These are measured run times, not independent hardware benchmarks or full-project production duration.

## Visual evidence actually inspected

- Initial draft:116frames across29scenes, reviewed in five sequence sheets. Complete selected scene renders and46.5s final-transition excerpt retained. Earlier alpha/fade seam sheets are negative evidence and do not represent final transitions.
- Final MP4: one72%sample for each scene in both formats, six contact sheets total. Also all28boundaries at−1,+5,+13frames in each format, eight final seam sheets. No alpha ghosting in those final samples; opaque page edge separates figures. Titles, source footer, owl and captions stay outside transitions.
- Actual main first/last frames, both mascot first crops, square u09/u21 and square last frame inspected at original dimensions. Caption/title regions remain inside frame. Fine report text and source notes are supporting evidence; full-page document text is not promised readable on a small phone screen.
- Named invoice/accrual/payment states, account movements, receivable/payable, advance/delivery obligations and opposite borrowing/repayment arrows appear in their appropriate scenes. Literal cue repair prevents the old early final-balance and numbered-question events. Detailed changes in review/changes-and-observations.md.
- No inserted logo layers. Retained entity photos use the earlier inspected crops; actual source/report/diagram samples show no readable brand emblems or creator watermarks. Mascot is the requested presenter. No generic r02 moving stock is used. Prepared unused car/page assets are not counted as output media.

## Reproduction and limits

Targeted TypeScript strict/noUnusedLocals check passed during source development; Python modules compile. Full export decode, loudness, mascot consistency, actual final still/seam extraction passed in vingroup_clarity_qa.py. Detailed hashes/results: final-verification.json; delivery copies checked byte-for-byte in delivery.json after archive.

Timing comes from matched ASR tokens/interpolation with corrected literal occurrences, not phoneme-verified forced alignment. No claim of continuous full-film AV listening, measured audience comprehension, voice-likeness acceptance, aesthetic approval or model training. Source facts remain historical6T2025 with their scope notes; this visual revision does not turn them into current daily payments.
