# Independent caption-layout review — Samsung r04

2026-11-24. Scope: actual regenerated preview layout, caption fit and preservation of operative evidence. The latest direct request authorizes Vietnamese burned captions and removal of repetitive “minh họa” labels, superseding the older no-burn preference. Preserve r03 as completed history. Only this r04 review file is owned by this reviewer.

## Observed inputs

Viewed all31 samples in qa/caption-layout-1.jpg and caption-layout-2.jpg, regenerated after the MX repair (20:45:33–34 local). Additionally viewed full-resolution preview frames1257,1349,1633,1723,3659,3772,5041,5778,6351. Read current samsung_subtitles.py, captions.json, timeline and media-window plan without editing them. Script text is byte-identical to r03. No new factual research, production editing, continuous playback or listening.

## Findings and closures

- **MX evidence overlap CLOSED in actual previews1633/1723:** recreated original chart at top120/height790 ends at910. “1Q25 /4Q25 /1Q26”, boxed2.8 and OP line remain visible above captions beginning990. Left attribution retains Samsung,2026 1Q,PDF10,KRW trillion and OP1Q26. Caption does not cover the operative number or its current-period label. There is no reason to move the subtitle nearer the chart baseline; that would reduce separation.
- **Other evidence metadata preserved:** DS53.7 and latest107.4 original boxes, indicator/units and period headings remain readable in inspected1257/1349 and5778 samples. Attribution at135 stays above the report image and outside the caption band. No operative evidence cell was observed covered by the new text.
- **Repetitive illustration labels removed in inspected samples:** full-footage restoration shows clean source pixels under the old lower-right badge; native Note text is absent from the cleared floor band. No obvious patch seam or residual badge observed in the31 previews. This is sample-scoped, not exhaustive all-frame removal verification.
- **“VÍ DỤ GIẢ ĐỊNH” appropriately retained:** small upper-left label on numerical-example Money views identifies hypothetical arithmetic without repeating a stock badge. At3659/3772 it does not cover coins,80-cost/20-remainder labels, actors or captions. This is consistent with the requested cleanup.
- **Captions stay clear of owl/action:** inspected frames keep the owl atleft, with subtitle boxes to its right. Test/acceptance scene5041, scarcity3180, money3659/3772 and AI6351 retain operative objects, contact area and values. The source footer has moved above the evidence, leaving a distinct bottom subtitle lane.

## All100 cue-fit measurements

Measured using actual BeVietnamPro-Bold.ttf at42px and current captions.json. Maximum box width including padding1401px (cue1); horizontal extrema across100 cues:x420–1821, inside the requested right-of-owl band. No horizontal overflow, no non-positive cue duration and no cue overlaps. Shortest cue687ms; subtitle content ends236667ms. No caption text/narration rewrite is required by these layout observations.

**P2, optional small fit correction:** cue8 (“Mình là Cú Đèn của Sự Thật Ẩn Giấu. Đây là”) has font bounding-box height59px. Current top padding10px plus59px requires69px in a68px-high backing image; the last glyph row can touch/clip the backing boundary. Increase backing height to72px (bottom1062, still inside1080) or shift text up2px while preserving diacritics. This is a1px glyph-boundary risk from font metrics, not an observed meaningful evidence/period obstruction or a master-blocking defect. The inspected preview set does not include this cue at native size.

## Verdict

**SHIP FOR BOUNDED PREVIEW LAYOUT. No actionable P0/P1 blocker remains in the reviewed regenerated previews.** The earlier MX-period-axis concern is explicitly closed by actual1633/1723 images, not merely by the intact2.8 bar. Weakest remaining layout detail is the optional cue8 one-pixel glyph-padding risk. Maintain42px single-line layout and current subtitle baseline; no broad redesign is warranted.

Export exists, but final encoded-frame sheets/QA were not yet observed at this preview closeout. This verdict does not establish final-MP4 all-frame correctness, exact AAC identity, full AV listening, user approval or publication readiness. Inspect final-caption sheets and read final measurements when available; retain this distinction in delivery.

## Final encoded-sample closeout

Viewed all31 actual export samples in qa/final-caption-1.jpg and final-caption-2.jpg, plus qa/final-frames/001723.jpg at full1920×1080. These final images preserve the corrected MX chart: all3 quarter labels, including1Q26, boxed2.8, OP indicator and source/page/unit remain visible above the caption. DS53.7, latest107.4, numerical-example labels, shortage/acceptance actions, owl and AI native comparison remain unobstructed in the selected final images. Repetitive lower-right illustration notes are absent. No new visible caption clipping or patch artifact was identified in this sample set.

Read producer qa/final-qa.json: outputSHA256eca8d63428d7d8b3b8c8b610412bbc3293672d8c0ee3e8cd5c1d8b896411a0f0;1920×1080p30;7103frames/236.766667s;fullDecode=true;−16.1LUFS/−4.8dBTP;owl bright-interior metric max14.21094 with0frames above28. Read audio-stream-identity.json: encodedAACIdentical=true; both hashes71af8f1b16d841a58023acc30eb5ec663b89f77947006f29f8c1e5c8c986c293. These are producer verification results inspected by this reviewer, not independently rerun measurements or continuous listening.

**FINAL BOUNDED VERDICT: SHIP. No remaining actionable P0/P1 blocker was found for this caption/label/evidence-layout revision.** The MX period-axis concern is closed on the actual exported frame, not only the preview. The optional cue8 font-padding note remains P2 and is not a delivery blocker; it was a font-metric risk outside the31 selected native-size samples. Keep the current subtitle baseline and42px single-line format. This conclusion supports delivery for user review and does not mean the user has approved aesthetic quality, nor that every frame was visually inspected. r03 review/source remain preserved; only this r04 CAPTION-REVIEW.md was edited.

## Focused cue8 padding correction — v2 preview

Viewed new full-resolution qa/preview-frames/000528.jpg (20:51:51 local), covering cue8 at17.600s. Accents in “Sự Thật Ẩn Giấu”, glyph bottoms and the single-line caption are visible inside the68px backing; owl and scene objects remain clear. Read updated draw call: text top8px instead of10, backing and caption-band position unchanged. SELECTED now includes528,32samples total.

Independently remeasured actual42px font bounding boxes for all100 captions: maximum glyph height59px (cue8), maximum glyph-height+8=67px≤68px; all100 fit this vertical condition. Cue8 interval17600–19960ms. **P2 glyph-padding finding CLOSED on corrected preview plus all-cue metrics.** No broader review was repeated. Final encoded528 image with the corrected draw call is still pending at this entry; older final-frames/000528.jpg predates this correction and was not used as v2 final evidence. Previous finalMP4/QA hashes above describe the preserved first-caption export, not the running v2 replacement.

Narrow reviewer task complete: **P2 padding CLOSED; no further preview correction requested.** Final encoded528 and the new exportSHA verification are explicitly assigned to the parent after QA; this closure does not claim those checks or user approval. Only CAPTION-REVIEW.md was modified.
