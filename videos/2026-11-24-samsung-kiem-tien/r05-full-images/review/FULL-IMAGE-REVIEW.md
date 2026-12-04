# Samsung r05 — bounded independent full-image review

Verdict: **ONE MORE PASS — one P1 must-fix.** The narrow-strip failure is corrected in the regenerated previews and sampled final export: the complete annual Sales/OP chart, left bars, legends and period labels are present. Keep this full-page/contain approach. The x330 cream seam is resolved. Remaining blocker: intrinsic phone wordmarks in the MX/NW page, confirmed in the encoded f1722 sample. This verdict is bounded to the inspected evidence, not full-film or user approval.

## Scope and evidence

Reviewed `qa/full-image-preview-1.jpg` and `qa/full-image-preview-2.jpg` in full. The actual sheets contain **30 samples**, and the directory contains 30 preview JPEGs, rather than the brief's stated 26. Inspected these eight JPEGs separately at native 1920×1080: f188, f233, f278, f324, f1349, f1722, f1811 and f5805. Read `assets/full-image-manifest.json`, `qa/preview-geometry.json` (20 evidence-frame entries), `TREATMENT.md` and `workflows/reference-video/samsung_full_images.py`.

Read all five original/display PNG pairs computationally, checked their recorded hashes and the three local source-PDF hashes, located the cited number on each local PDF page, and independently evaluated the renderer's bounds formula for all **809 evidence frames**. No files other than this review were written. No new research was conducted.

From the supplied frames alone: Samsung's quarterly operating profit exceeds the previous full year's result, with semiconductors contributing most of the first-quarter result; phone/network profit and the later quarter provide comparison. This matches the correction's intended evidence sequence. It does not establish the external authenticity of the local reports.

## Ranked findings

### P0

None identified in this bounded inspection.

### P1 — Phone-back wordmarks survive the header-only treatment

- **Location:** MX/NW, f1633–1811, 54.433–60.367 s; most evident in native `qa/preview-frames/001722.jpg` at 57.400 s, also visible faintly in f1811. Inspect the lower backs of the photographed handsets, approximately x550–750/y850–875 in f1722, especially the light-blue and purple phones.
- **Symptom:** faint intrinsic Samsung wordmarks remain within the product photograph. These are distinct from the permitted ordinary-text company attribution in the heading. Their low contrast does not satisfy the explicit no-wordmark rule.
- **Mechanism:** `prepare()` treats only source pixels `[2500:2860, 0:130]`; the phone photograph is outside that rectangle and remains byte-identical to the original there.
- **Required fix:** separately treat only the intrinsic phone wordmarks in the display derivative, preserving handset shape, the complete page, chart, 2.8 OP value, period labels and all data. Record the additional treatment rectangles and derivative hash; retain the original. **Do not crop the page or remove the phone photograph to hide them.**
- **Re-check target:** inspect the repaired full-size start/peak/end and encoded MX/NW samples; no recognizable phone wordmark, no rectangular patch edge, blur halo or altered chart pixels.

### P2 — Small evidence values have limited viewing-size headroom

At f1722, the true boxed 2.8 is readable in the native frame but substantially smaller than the quarterly headline figures; the DS row/column context is similarly dense at f1349. The contact sheets alone cannot establish comfortable reading on a small display. This is not a reason to restore a strip crop. If further emphasis is needed, use a brief, faithful enlarged numeral outside the intact source page while leaving its original rectangle, period and unit visible. This is optional polish, not a demand to redesign the correction.

## What passes within this scope

- **Completeness/context:** all PNG pairs are 2880×1620, matching 1440×810 PDF pages. No source crop is used. Annual f188/f233/f278 retain both chart groups, Sales, OP, all six bars, baselines, legend and year/quarter labels. Other sampled pages retain their titles, comparison periods and units; source/PDF-page attribution remains visible above each page.
- **Number-box truthfulness:** each searched value occurs once on its designated page, and every stored rectangle matches that PDF text rectangle plus the declared padding: annual 43.6T/p5, quarter 57.2T/p5, DS 53.7/p6, MX/NW 2.8/p10, latest 107.4T/p5. Native frames show the expected OP/operating-profit context; the MX/NW box encloses 1Q26 OP, not Sales.
- **Contain geometry:** independently recomputed extrema across all 809 frames are x392–1848/y141–960. Width varies 1310–1456 px; height is rounded from the original 16:9 ratio. Each page starts complete, grows and returns complete. The sine-squared scale has zero endpoint slope; this supports the intended smooth arc but does not prove playback smoothness.
- **Non-occlusion:** page left edge stays at least 62 px right of the preserved owl strip ending at x330; bottom stays at least 20 px above the caption-preservation band starting at y980. Native samples show no caption/number/axis/mascot overlap. Vietnamese burned captions are accepted under this task's explicit instruction.
- **Treatment integrity:** all 15 recorded source/image hashes match. Original/display pixel differences are confined to the declared header rectangle on every page; none occur elsewhere. No obvious header-fill patch edge or duplicate number was seen in the inspected native previews. The phone-wordmark finding demonstrates the limit of this header-only treatment.

Scoped scores: completeness/context 9/10; box truthfulness 9/10; contain geometry 9/10; sampled non-occlusion 9/10; small-value readability 7/10; branding treatment 5/10. Full-film hook, rhythm, motion playback and sound-sync axes are unscored because this review does not contain the necessary moving/audio evidence.

## Limits and handoff

### Re-check of regenerated previews and final encoded samples — 24 November 2026

Re-read the updated renderer: the fill now samples `frame[100,100]` from the decoded r04 frame. Viewed both regenerated preview sheets (written 21:24:16–17 local), including all 30 samples, and separately viewed regenerated native f233 and f1722. The previously visible x330 cream boundary is absent. In all 20 evidence preview samples, RGB pixels across columns 329/330 match exactly over rows 40–699. This is a bounded flat-background seam check, not a whole-frame pixel-identity claim. Page edges, source font/content, number boxes and caption/owl separation remain intact in the reviewed frames.

Final sheets arrived during this re-check. Viewed `qa/full-image-final-1.jpg` and `qa/full-image-final-2.jpg` (written 21:28:39 local), covering all 30 encoded samples; separately viewed native `qa/final-frames/000233.jpg` and `001722.jpg`. Annual f233 retains the complete chart, Sales/OP labels, all bars and periods with no visible cream seam. Encoded MX/NW f1722 still contains faint recognizable phone-back wordmarks, particularly the light-blue handset. **P1 remains open; the seam repair does not close it.** No new clipping, caption occlusion or duplicate-number artifact was observed in these sampled final frames.

Final sheet SHA256s: sheet 1 `7ca65593c9ab7d9ba4ded83dfae04d5e8c55842ade82319b9985988e4e0c88ca`; sheet 2 `a7779db6044710ab96be9093da210aae88871df018a9c4c9ff02f99bbbbfc377`. The unchanged MX display derivative still hashes to `b242b16e045a0441e1905b45f06f60800581c7749aa95ceb409e6f56b89ef6cf`.

Read the main pipeline's `qa/final-qa.json`, `qa/audio-identity.json` and `qa/change-scope.json`. They report 1920×1080/30 fps, 7103 frames, full decode, −16.1 LUFS/−4.8 dBTP, 7103 owl-region checks with no threshold failures, matching AAC stream hashes and 6294 unchanged pre-encode frames. The final-QA record identifies MP4 hash `c8c10dc81f3bb541cfac599562681a3f4f4631cb43f839f2b6c5a7b8cceb61ff`. These are **read pipeline receipts**, not independently rerun measurements or evidence that the remaining branding defect is resolved.

No continuous video playback or AV listening was performed. Full-film motion, exact caption timing, all-frame semantic owl continuity, 20% real-footage retention and unsampled compression artifacts were not independently verified here. Bounds checks evaluate the drawing formula, not every encoded frame. Local source matching is not independent financial-source authentication. The earlier eight-native-frame inspection remains part of the initial pass; the regenerated/final pass's separate native inspections are specifically f233 and f1722.

**Weakest shot:** MX/NW, f1722. Fix its residual phone wordmarks, then re-check the repaired encoded samples. The complete-image and seam corrections should be retained. Neither this review nor a technical pass constitutes user approval.


## Scoped closure after phone-wordmark repair — 24 November 2026

**Current bounded verdict: SHIP for this correction; prior P1 CLOSED. No P0/P1 identified in the rechecked scope.** This appended finding supersedes the earlier open-P1 verdict only for the repaired MX phone wordmarks; all previous review text and its evidence remain preserved. The earlier P2 small-value readability observation remains optional polish. This is neither full-film approval nor user aesthetic approval.

**Current artifact identity.** Independently hashed the current `exports/Samsung-r05-16x9.mp4`: SHA256 `4dd8a287ca3c51a8672274d91199db4b3a756d541646653ece181a6e3766630d`, matching `qa/final-qa.json` and main's current preflight. Inspected the current native 1920×1080 encoded-sample JPEGs f1633 (54.433 s), f1722 (57.400 s), f1811 (60.367 s), and annual f233 (7.767 s). Also decoded those four frame indices directly from this MP4 into memory to check sample correspondence: mean absolute RGB/BGR-channel differences from the saved JPEGs were 0.608–0.618/255, consistent with JPEG sample compression; this is not a pixel-identity assertion.

**Visual closure.** Viewed the complete 2880×1620 MX display derivative, an enlarged handset-only diagnostic closeup, and an enlarged encoded f1722 handset closeup. The previously recognizable phone-back wordmarks are absent. No obvious rectangular repair boundary, blur halo, broken handset outline or changed camera geometry was visible. Native encoded f1633/f1722/f1811 retain all four phone backs and the front-facing handset, the complete Results/Outlook page, the Sales/OP graph, its periods/unit and the rectangle around 1Q26 OP 2.8. Page edges remain clear of the owl and preserved captions. The start/peak/end samples show the complete page growing and returning complete, rather than a narrow crop. Annual encoded f233 retains both chart groups, all six bars, Sales/OP headings, baselines, legend, quarterly/year labels and boxed full-year 43.6T. No new clipping or cream seam was seen in these four native samples.

**Mask integrity.** Read `assets/full-image-manifest.json`, `qa/bounded-brand-repair.json` and `samsung_full_images.py`'s `repair()` without executing it. The additional source-pixel rectangles are `[201,1408,255,1448]`, `[315,1410,371,1450]`, `[429,1410,484,1450]`, `[576,1410,633,1450]`; the header rectangle remains `[2500,0,2860,130]`. Independently checked MX original SHA256 `2b06b1580cea4383e434ef2cabfa13bf3d10c44c17b5e71f5e754a8106d60f6a` and repaired display SHA256 `43b604cfcb59546dce6a328d1661ad5f08b7425dc876ad269fba14b9554b0052` against the manifest. Both match. Original/display dimensions remain 2880×1620 and `crop` is null. An independent original/display pixel comparison found **zero changed pixels outside the union of those five declared rectangles**; changed pixels within the four phone masks number 1996, 2101, 1865 and 1969 respectively. The chart, report text and other page content outside the masks are therefore unchanged at source-image level. The repair receipt records re-encoding only frames [1633,1883), with packet copies before/after; that packet-copy claim was read, not independently re-audited here.

**Scope retained.** Whole-image framing with a smooth zoom and return remains the user's standing requirement for future videos; this review preserves that direction and does not authorize cropping away data to hide branding. Stills support completeness at the sampled positions, not continuous playback smoothness. Exact r04 captions/audio remain locked by this task; audio/caption identity, 809-frame bounds, unchanged 1422 footage frames, full decode, loudness and packaging belong to main's verification and were not rerun in this closure. No continuous viewing or listening, exhaustive logo clearance, full-film timing assessment or financial-source authentication is claimed. The densest sampled shot remains MX/NW f1722 because its evidence value is small, but the previous branding blocker is resolved. Only this review file was appended; no render, asset change or packaging operation was performed.
