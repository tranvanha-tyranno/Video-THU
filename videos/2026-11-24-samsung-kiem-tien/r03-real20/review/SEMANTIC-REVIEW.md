# Independent semantic review — Samsung r03-real20

Review stage: initial interval proposal; NOT a final-render clearance. 2026-11-24.

## Scope and fixed constraints

Read root AGENTS.md, video-director/SKILL.md and references/quality.md, r02 script.txt, timeline.json, current media manifest and r03 raw download receipts. Only this review file is owned by this reviewer. Voice/script/7103 frames (236.766667s), 1920×1080/30fps, supplied continuous owl, separate SRT and no-logo rule remain fixed. No production/media writes, downloads, new fact research or added user approval gates.

## First proposal: 1422 frames / 47.400s (20.020%)

Frame intervals are half-open [in,out); SMPTE is HH:MM:SS:FF at30fps, OUT excluded. Times come from existing scene/shot boundaries and wordTimes, not a fresh audio alignment. Proposals are placement candidates, NOT claims that cropped footage is already safe. All generic stock carries concise “Hình minh họa” and must never be presented as Samsung premises, employees, HBM models or actual transactions. For simultaneous live/animation shots, count timeline seconds once; do not claim full-frame footage or an area-weighted20%.

| Scene | Exact TC IN–OUT | Frames | Seconds | Narration | Candidate / required treatment |
|---|---|---:|---:|---|---|
| e01 | 00:00:12:09–00:00:14:03 | 369–423 | 1.800 | Điện thoại bán chạy đến thế sao? | phone — Use only as ordinary phone-use context, never proof of sales. |
| e03 | 00:00:29:20–00:00:32:07 | 890–967 | 2.567 | Ti vi, đồ gia dụng cũng đi theo phía này. | remote → laundry — Switch remote to laundry at f914 (30.467s), close to đồ gia dụng at30.487. Laundry MUST exclude visible Electrolux; no product/model attribution. |
| e03 | 00:00:34:22–00:00:37:08 | 1042–1118 | 2.533 | Họ đặt mua linh kiện để làm thiết bị và hệ thống của chính họ. | pc-build — Illustrate assembling a system only; do not imply this person places a Samsung order. Keep order simulation or return for two-customer payoff. |
| e04 | 00:00:51:26–00:00:54:13 | 1556–1633 | 2.567 | Muốn tìm động cơ, mình phải nhìn vào linh kiện. | board — Electronic component inspection only; not a memory die, HBM or fabrication. |
| e05 | 00:01:00:12–00:01:05:21 | 1812–1971 | 5.300 | Quầy điện thoại vẫn làm ra tiền. Nhưng nếu chỉ đếm máy bán được… | phone — Inset/context alongside existing shop→portal action; ordinary use does not prove purchase/revenue. End BEFORE Samsung memory-record claim. |
| e06 | 00:01:11:19–00:01:17:02 | 2149–2312 | 5.433 | Phòng máy cần bộ xử lý mạnh… Dữ liệu phải được đưa đến liên tục. | cpu → cables — CPU means processor only (f2149–2255); cables means general data connectivity (f2255–2312). Keep bottleneck worker from f2312. |
| e06 | 00:01:23:12–00:01:26:10 | 2502–2590 | 2.933 | Với hệ thống AI, bộ nhớ và đường truyền dữ liệu cũng quan trọng như vậy. | room → cables — General system context, switch to cables around f2527/84.233s at đường truyền; never label network cable as memory/HBM internal interconnect. |
| e07 | 00:01:37:25–00:01:40:02 | 2935–3002 | 2.233 | …cùng những loại dùng trong máy chủ và thiết bị khác. | room — General server context only. HBM stack/bandwidth mechanism untouched; no Samsung facility claim. |
| e11 | 00:02:35:05–00:02:36:19 | 4655–4699 | 1.467 | Làm ra rồi còn phải kiểm tra. | board — Generic board inspection as context inset; retain simulated chip testing/result. Do NOT use solder repair as wafer production; LED bench test is not HBM qualification. |
| e12 | 00:02:42:27–00:02:47:08 | 4887–5018 | 4.367 | Còn khách hàng cũng cần đúng loại phù hợp… Kỹ thuật viên lắp linh kiện… | pc-build → cpu — PC-build f4887–4975; actual CPU seating f4975–5018. Exit at f5018 /167.267, BEFORE chạy kiểm tra at167.280. Keep test→accept→lift→carry→lower→receipt sequence visible. |
| e15 | 00:03:25:21–00:03:27:29 | 6171–6239 | 2.267 | Điện thoại là thứ mình thấy mỗi ngày, nhưng trong quý đang xét… | phone — Return to simulation before mảng bán dẫn at208.593; do not turn phone use into evidence for company profit. |
| e15 | 00:03:30:18–00:03:35:09 | 6318–6459 | 4.700 | Nhu cầu AI, nguồn cung chưa theo kịp, giá và sản phẩm giá trị cao cùng tạo lực đẩy. | room — CONDITIONAL substantial live inset, causal three-factor simulation remains primary and unfolds. Room supports AI context only, NOT supply/price/high-value-memory proof. Weakest candidate; reject if it visually substitutes for those mechanisms. |
| e15 | 00:03:35:09–00:03:40:19 | 6459–6619 | 5.333 | Lần sau đọc tin một hãng lãi lớn… họ thực sự đang bán thứ gì? | phone — Show generic reading/scrolling, not legible fabricated financial news. Preserve question/door callback in animation. |
| e16 | 00:03:40:19–00:03:44:16 | 6619–6736 | 3.900 | Bạn từng nghĩ điện thoại hay bộ nhớ mới là động cơ kiếm lãi… | phone + board — Generic comparison context in substantial live inset; board is generic electronics, not identifiable memory. End at224.533; host/bình luận remains. Conditional if memory is depicted as unrelated board: use canonical illustrated memory beside phone instead. |

The early/middle/late spread is deliberate. Do not increase the ratio by covering e08 f3108–3533 (103.600–117.767), e09 f3533–4002 (117.767–133.400), or e12 f5018–5217 (167.267–173.900). The CPU insert ends before testing; the original testing, acceptance and delivery actions must stay visible. Preserve report scans and exact-cell boxes; report/photo screen time is NOT moving footage.

## Source samples actually inspected

- Existing qa/raw-candidates.jpg: CPU source0.5/3/6/9s, PC-build0.5/3.5/6.9/10.4s, laundry0.5/6.2/12.4/18.6s (12 images). CPU visibly enters socket; PC-build is screwdriver work on a tower; laundry shows loading/unloading appliances. Laundry has visible Electrolux wordmark in these raw samples. Uncropped use violates no-logo rule.
- Additional in-memory four-sample strips at10/40/70/90% of each source: remote0.95/3.81/6.66/8.57s (9.52s source); solder1.32/5.30/9.27/11.92s (13.24s); test4.58/18.34/32.09/41.26s (45.85s); phone2.37/9.49/16.61/21.36s (23.73s); room3.15/12.61/22.07/28.38s (31.53s); cables2.35/9.39/16.43/21.12s (23.47s); board-intra1.85/7.39/12.93/16.63s (18.47s). No files were created for these strips.
- Observed: remote is vertical hand+remote (TV/display not shown), requiring a crop/layout that retains operation without suggesting product identity. Solder is hand soldering a green PCB, not wafer fabrication. Test is a generic breadboard/LED/power-supply bench, not memory or customer acceptance. Phone is a person scrolling; it shows no purchase/transfer. Room is camera movement across populated server racks; cables is network equipment/link LEDs; board is magnifier inspection of a PCB. Neither board nor cables identifies HBM.
- Samples support subject and visible state changes only. They do not prove all-frame logo absence, action quality between samples, source licensing, exact speech synchronization, continuous AV playback/listening, full-render quality or user approval. Raw receipts identify assets; a download URL alone is not a complete rights review.

## Ranked findings / concrete checks for parent mapping

1. **P1 — Raw laundry wordmark.** f914–967 proposed: choose a derivative crop excluding machine/panel branding for the entire selected interval while retaining hand+laundry action, or omit this clip. A label cannot repair the logo violation. Check start/action peak/end and source movement across crop.
2. **P1 — CPU/memory/fab confusion.** CPU only under processor/system assembly/install; never e07 HBM stack or e10 high-value-memory claim. Solder/LED bench cannot substantiate semiconductor production or customer qualification. Preserve native mechanism for those claims.
3. **P1 — e12 timing.** CPU must leave before f5018 (167.267s) so inspection, acceptance and complete handoff remain visible. Footage of a screwdriver cannot replace running a test; LED lights cannot stand for customer acceptance. Source Install() begins its simulated pass indicator at local1.1s (166.933s), before the spoken “chạy kiểm tra”167.280s. Therefore the CPU insert must be an inset with native installation/test motion still visible, or end by f5008 (166.933s); returning only at f5018 misses the start of that state change. Do not restart the animation at the return cut.
4. **P1 if used as substitution — late context.** e15 f6318–6459 only works as an inset accompanying the existing unfolding three-factor causal simulation. A server pan alone does not show scarcity, price changes or high-value product mix. e16 board must never be labelled identifiable memory. These two conditional windows are not pre-cleared footage.
5. **P2 — ratio accounting.** 47.400s is planned visible live footage, including simultaneous animation. Verify selected source intervals actually decode and move, no freeze/loop padding, no overlap double-counting; list photos/report scans separately. If a conditional insert fails, report the shortfall and use better-matched footage rather than expanding unrelated stock.
6. **P2 — late repetition / source limitation.** f6459–6736 is9.233s of successive phone-related candidates: avoid one continuous identical scroll crop. Alternate purposeful composition with the illustrated phone/memory contrast and host. Read-only source inspection also shows e15 payoff currently routes to Share(), which draws the53.7/57.2 profit-share graphic, not a three-factor causal simulation. The proposed conditional room inset must not be mistaken for proof that such a three-factor animation already exists. Parent mapping/render must establish which causal actions actually remain visible.

## Current verdict

**ONE MORE PASS — parent mapping and rendered crops not yet present at initial review.** Provisional interval plan totals47.400s, not an achieved or semantically cleared ratio. Weakest planned shot: e15 AI/supply/price payoff inset; the server footage only supports one of those ideas. Hook, readability, composition, motion, transitions, continuous owl, all-frame branding and sound sync of r03 are UNVERIFIABLE until the parent provides actual render samples/measurements. This is a bounded semantic review, not full-film aesthetic approval.

## Follow-up: adopted adjustments and actual mapping inspection

The direct follow-up adopts the interval plan with e06 room f2074–2149 retained, e15 room reduced to f6318–6384, e16 phone-only inset with native illustrated chip retained, e05 and late e15 phone as insets, no RAM/solder/LED-test substitutions, and explicit crop derivatives composited over exact r02 frames with unchanged audio. This supersedes the older provisional table where inconsistent. No new research performed.

Read actual r03 media-windows.json:20 non-overlapping windows; sum1422frames=47.400s=20.019710% of7103frames. Net arithmetic is correct: +75frames existing e06room, −75frames late room. e08/e09 remain outside all insert windows. e16 maps only phone; RAM/solder/test are absent. These points pass mapping-level inspection only.

**Open mapping findings before crop review:**

- **P1 / live15 f4975–5018:** JSON still says layout=full. This covers native Install() test onset f5008–5017 (166.933–167.267s). Use an inset that preserves the native install/test action, or end the full replacement by f5008 and account for the10frame ratio reduction. Preserve the underlying r02 animation time; no reset at return. Source CPU6.20/6.67/7.15/7.60s were additionally sampled in memory: fingers finish seating then withdraw, so the selected source segment has a real action, but cannot replace testing.
- **P1 / live18 f6459–6522:** JSON still says layout=full, whereas the direct follow-up specifies inset support across f6459–6619. Set live18 to inset too; retain existing shop/portal/host composition and inspect the final window bounds for occlusion. Live19 is already inset.
- **P2 / live17 f6318–6384:** narration field “Nhu cầu AI” understates the actual covered speech. Existing wordTimes place “nguồn”211.173s, “cung”211.733s, “chưa theo kịp”211.893–212.213s. The2.2s insert includes that supply clause. Correct the map wording to “Nhu cầu AI, nguồn cung chưa theo kịp”; keep room explicitly general AI context and native explanatory graphics visible. Do not claim that the shortened insert covers only the AI phrase. No timing change is needed if composition makes this limited role clear.

Crop derivatives and composited r03 frames are not yet present at this mapping inspection. Laundry/drum+hand crop, continuous owl, inset placement, logo exclusion, actual rendered transitions, outside-window identity and audio identity remain unverified. Current verdict remains **ONE MORE PASS**, with concrete mapping corrections above; no user approval gate is added.

### Derivative check immediately afterward

Four derivatives became available during this review. Inspected in-memory frame strips from assets/derived/*-1080p30.mp4:

| Derivative | Source-time samples | Observed bounded result |
|---|---|---|
| laundry |9.00,9.60,10.10,10.73s| Panel/visible Electrolux wordmark is excluded in all4 samples; drum, hands, linen entering drum and empty returning hand remain legible. The specific raw-logo finding is closed for these sampled crop frames only. Not all-frame branding clearance. |
| cpu |2.50,4.20,6.20,7.60s| Processor seating/release action retained; appropriate generic processor/install subject. Fine PCB/CPU markings need full-resolution final-crop review; no HBM/factory attribution is supported. |
| pc-build |1.00,3.50,5.00,7.90s| Screwdriver and hand contact with open tower retained. Supports general assembly context; no order, system test or customer acceptance is shown. |
| remote |2.00,2.26,2.52,2.77s| **P2:** the landscape crop clips most of the remote along the top edge; thumb/hand dominate and buttons are not sufficiently visible. For the0.8s “Ti vi” beat, lower/reframe the content so the remote body and button operation read promptly, or keep an illustrated television visible beside it. Do not stretch a vertical source to fill16:9. |

These16 derivative samples supplement the8 raw CPU action samples above. They do not constitute continuous playback/listening. No composited r03 frame sheet/export is yet available, so the actual owl, inset occlusion, report preservation, seam behavior and unchanged-image/audio claims remain unverified. Status: **ONE MORE PASS — mapping fixes and composite inspection outstanding**. Weakest actual sampled crop: remote, because the named control is largely cut off.

## Selected-crop review —60 parent-supplied samples and first composites

Read assets/media-manifest.json (8 entries:4 existing videos+4 new derivatives), current media-windows.json, timeline and samsung_real20.py read-only. Viewed all60 tiles of qa/cropped-selected-1.jpg, -2.jpg, -3.jpg: exactly start/middle/last source frame per20windows. Also viewed actual parent-generated qa/render-frames/000369.jpg,000890.jpg,000914.jpg at1920×1080, plus a native-pixel crop of phone source2.5s in memory. No new research or production writes.

### New bounded findings

1. **P1 — live05 f1556–1633 and live13 f4655–4699, weak visible subject.** The selected board sources9.00/10.27/11.53s and2.00/2.73/3.43s show a large magnifying-lens rim, blurred blue work surface and an indistinct board in the background. Individual components or a checking operation are not readable. The title “Kiểm linh kiện” does not supply the missing visual action. Select a sharper existing source interval/reframe so the actual board and inspection tool/contact can be recognized in first/middle/last final frames, or retain the native inspection picture with a supportive inset. Do not replace this with soldering/LED test as semiconductor production. This is a clarity/suitability finding, not a claim that the source contains no movement.
2. **P1 — live01 f369–423, visible app symbols under no-logo rule.** Phone source2.50/3.40/4.27s and actual composite000369 show the app grid. The native-pixel crop confirms recognizable app icon artwork (including the blue App Store symbol and multicolor Photos symbol); lack of a handset maker wordmark is insufficient for an all-logo ban. Avoid the app-grid interval or obscure/exclude branded screen content while retaining visible finger/device action, and inspect the selected final interval. Later list-screen phone samples do not visibly reproduce this grid in the sheets, but their own final source intervals still need verification. No specific phone make/model is inferred.
3. **P2, confirmed actual composite — remote f890–914.** qa/render-frames/000890.jpg retains only hand, a partly clipped remote near the upper edge, sleeve, knee and wall. The TV is absent;0.8s cannot recover the missing subject. Reframe to show the remote body/buttons promptly, or retain an illustrated TV alongside this action. Prior remote finding remains open.

### Existing findings: precise status

| Finding | Status from inspected evidence |
|---|---|
| Raw laundry Electrolux panel | **CLOSED FOR SAMPLED CROP/COMPOSITE:** selected9.00/9.87/10.73s and composite000914 retain loading hand/linen/drum, exclude branded upper panel. No all-frame logo claim. |
| CPU confused with memory/fab | **CLOSED AT MAP/SUBJECT LEVEL:** live08 depicts processor placement, live15 generic installation; no CPU mapped to HBM stacking, RAM/solder/test absent. Exact final CPU markings not cleared at sheet scale. |
| e12 native test onset covered | **OPEN, limited10frames:** live15 still full4975–5018. The speech cut before “chạy kiểm tra” is correct; this closes the spoken-clause-overrun concern. However native pass indicator begins atf5008, so10frames of its onset are hidden. Need inset or visible complete progress/result after return to close the continuity concern. Do not call the voice cut wrong. |
| live18 inset instruction | **OPEN in written map:** f6459–6522 still full, live19 inset6522–6619. Direct adopted adjustment requested inset across6459–6619. Actual late composites not yet available. |
| e15 AI-only map wording | **OPEN metadata precision:**6318–6384 spans AI plus supply clause; change map narration description or clearly record limited-context role. |
| e16 board-as-memory | **CLOSED AT MAP LEVEL:** only phone inset; illustrated chip remains base. Need final composition to confirm chip unobscured. |
| e08/e09 protected | **CLOSED AT WINDOW PLAN LEVEL:** no insert overlaps3108–4002. Not an independently measured final-frame identity result. |
|1422frames temporal coverage | **CLOSED AT PLAN LEVEL:**47.400s; no still/report counted. Room/cables have camera/LED activity; movement measurements alone cannot establish a manufacturing action. |

### Composite and sound boundaries still to check

Actual early composites000369/000890/000914 show supplied owl and labels; their host is visible and is not covered. For inset rectangle(360,160,830,467), occupied extent isx360–1190,y160–627, plus3px border. It clears the declared owl rectanglex45–300,y750–1050. It overlaps the native left phone in Share() (center650,450, approxx588–712,y335–565), so **e15 live17 hides the left comparison object** if this same inset is applied unchanged. The right chip (center1390,450,size250) lies outside it. This is a concrete source-coordinate overlap, not yet an observed late composite: show native comparison elsewhere or place the inset where both operative subjects remain legible. Likewise inspect e16 native left phone and all shop/portal action paths; keeping the right chip alone does not guarantee the comparison survives.

Read-only sound review: mix() reuses voice/music source stems, mutes SFX under all full windows with20ms edgefades, then loudness-normalizes the newly summed mix. This supports “same voice take/music source, no TTS/time stretch”; it does **not** support bit-identical final audio. Blanket mute also cannot detect whether a long Foley tail still corresponds to an action seen just before the cut. No listening or final loudness/sync review was performed here. Report source-stem retention and final-mix changes separately.

**Verdict: ONE MORE PASS.** Source-selection fixes are remote readability, blurry board inspection and visible phone app artwork. Laundry crop concern is closed only within observed samples. Late inset occlusion and e12 visible test continuity await actual composite evidence. These are local bounded fixes, not an added user approval checkpoint; only this review file was modified.

## Latest concrete direction: full phone shots / small AI inset

The newest direct instruction supersedes earlier tentative callback-inset implementation decisions. Review against it; the former “live18 must be inset” finding is **WITHDRAWN / SUPERSEDED**, not an enduring user constraint. New direction: full phone1812–1971,6459–6619,6619–6736; only live17 is inset; CPU ends5008; live16 begins6161; remote crop y300. Expected temporal coverage remains1422frames=47.400s, with full1356frames=45.200s and inset66frames=2.200s.

### Direction-level assessment

- **Full phone instead of face-blocking inset: supported.** Viewed actual superseded qa/early-insert-preview.jpg (14 tiles): f1812 and1818 hide the buyer's head with the large inset; later portal samples also obscure the operative object. Full replacements remove that clutter, while shop/portal examples elsewhere can carry the mechanism. Do not preserve an inset merely to satisfy an obsolete review instruction. Full live shots still need owl and truthful illustration labels, and must avoid app logos. Core shortage/money/test/acceptance intervals stay protected.
- **Small AI inset: supported in source coordinates.** Either(860,170,380,214) or(850,150,400,225) lies between native Share() phone and right chip. For the larger option, extentx850–1250,y150–375 clears native phonex≈588–712,y335–565 and chipx1265–1515,y325–575, including3px inset border. The phone/chip comparison, bar belowy720 and title above the inset can survive. Use this only for general AI context; mapping must accurately say the supply clause is also audible. Actual composite needed to verify scaled close-view bounds and label placement. Small inset contributes2.2s temporal presence, not2.2s full-frame-equivalent footage.
- **CPU ends5008: resolves the proposed10frame test-onset obstruction.** Full[4975,5008) is1.100s and returns at native pass-indicator onset166.933s. The speech alignment was already correct; this improves visual continuity. Full decoded-base compositing must retain the original test timeline after return.
- **Phone starts6161: reasonable compensation.** It begins205.367s, about0.327s before the phone clause205.693s and after the final spoken “năm?” starts205.053s. This is a short motivated lead into the everyday-phone contrast, not a processor/memory mismatch. Verify the outgoing question remains clear and no report cell is interrupted. Extending this exact phone source window by10frames adds no new semantic subject.
- **Remote crop y300: plausible correction, awaiting derivative.** Viewed qa/remote-full.jpg: the vertical raw source shows remote body around upper-middle frame, with ample room for a higher16:9 crop than old y600. Re-crop can recover the control; inspect selected2.00/2.40/2.77s after regeneration. The old clipped crop finding stays open until those actual frames show the remote.

At this direction read, media-windows.json and samsung_real20.py still contain the superseded large-inset map/box and CPU5018 endpoint. Treat them as old implementation in progress, not an additional creative dispute. No new render/crop closure is claimed from the verbal plan alone. Prior independent findings about blurred board inspection and app-grid symbols remain applicable; the layout changes do not address them.

**Latest verdict: direction supported; bounded implementation re-check required.** Retain first composite as superseded evidence. Close the face-occlusion finding only after new full phone composites, test-onset finding at new5008 seam, and remote finding after revised crop. Only this review document was edited.

## v2 actual sources / early-composite closure

Viewed all60 regenerated selected-crop tiles (cropped-selected-1/2/3.jpg, written20:32:53–54 local) against the updated20-window map. Map now has live05/live13=inspection, live01phone offset10.0, live06phone offset12.0, CPU4975–5008, phone6161–6239, live17 corrected AI+supply clause, only live17 inset. Totals independently recomputed: full1356frames45.200s, inset66frames2.200s, total1422frames47.400s. Script box is850,150,400,225. Actual new inspection manifest includes source/derivative hash, creator, Pexels7314028 URL and bounded generic-inspection scope. Original r02 script/narration facts need no rewrite for these changes.

**Source findings closed in the observed scope:**

- **Blurred board inspection CLOSED:** new source samples5.00/6.27/7.53s and2.00/2.73/3.43s clearly show fingers placing/turning a small green PCB behind a magnifier, with readable trace/solder-point structure. This visibly depicts generic board observation. It does not show wafer fabrication, HBM testing, an accepted production batch or Samsung premises. Current labels/scope do not claim those. Actual v2 composites001556 and001594 confirm readable board and owl.
- **App-grid artwork CLOSED FOR SELECTED SAMPLES:** live01 now10.00/10.90/11.77s and live06 now12.00/14.63/17.27s show list/keyboard UI instead of the earlier app grid. Other selected phone windows also show list UI in their three samples. New actual composite000369 confirms this change at full resolution. No recognizable brand icon/wordmark identified in these inspected samples; this is not all-frame logo clearance.
- **Remote clipping CLOSED FOR SELECTED SAMPLES AND FIRST COMPOSITE:** regenerated2.00/2.40/2.77s and actual v2 composite000890 show the black remote body and hand/thumb within frame. Generic TV-control context reads promptly; no television model or Samsung identity is asserted.
- **e05 face-blocking inset CLOSED IN INSPECTED v2 COMPOSITES:**001812/001891 show clean full-frame live phone plus supplied owl/illustration label; no inset is covering native actors' faces because the old store frame is replaced during this window.001971 returns to native rack/technician. This follows the latest authorized direction, not the superseded inset instruction.
- **AI map wording CLOSED:** live17 narration now says “Nhu cầu AI, nguồn cung chưa theo kịp” and scope explicitly limits room to AI context, not supply/price evidence.

v2 early images verified by new write times (e.g.00036920:33:31,00155620:33:56,00181220:34:02); old late render-frames/seam sheets still coexist while the render runs. Do not treat older late files as v2 evidence. The existing first-composite picture and coverage receipt are retained under renders/first-composite/. Remaining bounded checks: new5008 test return, live17 small-box non-occlusion, late full-phone callbacks/return and final coverage receipt. Current source-selection must-fix findings are closed within samples; final composite clearance is still pending.

## v2 composite closure — latest bounded verdict

Render-v2 completed. Viewed all regenerated composite-seams-1/2/3/4.jpg sheets (written20:36:18–26 local):32+32+32+12=108 samples. They cover selected before/start/+6/middle/last/after positions for live windows plus first/last film frame, with shared boundaries deduplicated. Also viewed full-resolution v2 frames000369,000890,001556,001594,001812,001891,001971,005007,005008,006318,006351,006383,006384,006459,006619,006736 (16images). These are compositing-stage picture samples, not proof of encoded final-MP4/audio quality.

| Bounded finding | Closure from actual v2 composites |
|---|---|
| Remote clipped | **CLOSED:**000890 and sheet890/896/902/913 show complete remote body, hand and control gesture; no obvious wordmark identified in those samples. |
| Blurred board | **CLOSED:** live05 andlive13 now show held green PCB/visible traces under magnifier. Labels remain generic; classify as contextual inspection, not semiconductor production/qualification proof. |
| App grid | **CLOSED WITHIN OBSERVED SAMPLES:** live01/list offsets and all selected phone tiles show list/keyboard UI; branded app-grid artwork from the rejected interval is absent. |
| Laundry panel branding | **CLOSED WITHIN OBSERVED SAMPLES:** drum/linen/hand retained, panel excluded. |
| e05 face obstruction | **CLOSED:** actual full phone replaces the large face-covering inset; owl remains visible. Native explanation exists outside this authorized replacement. |
| CPU hides start of test | **CLOSED:**005007 is last live CPU frame;005008 returns to native installed-chip/test-screen scene at166.933s. Current map has no later e12 insert, so acceptance/lift/carry/lower/receipt are not newly covered. No animation reset introduced by the observed cut. |
| Large AI inset hides comparison | **CLOSED FOR OPERATIVE CONTENT:**6318/6324/6351/6383 retain illustrated phone, chip body, bar, number and owl. Small room inset sits above/between the objects;6384 removes it cleanly. It remains general AI context with explicit illustration label, not evidence of supply/price. |
| Late callback inset obstruction | **CLOSED:**6459 onward and6619 onward are full phone under latest direction;6736 returns to native phone/chip/host scene. No actors' faces are obscured by an inset. Earlier inset-only instruction is superseded. |
| AI-only wording | **CLOSED:** map accurately includes supply phrase and limits the room's semantic role. |

Read completed v2 coverage.json:7103totalframes,1422liveframes (20.019710%), full1356/45.200s, inset66/2.200s,5681outside-windowframes. The producer receipt reports equal outside-window pre-encode hashes,260fac9ae6dd62fdcd5c973f309cc2ac26c16183351d1afb9241c839de2282b7. Read-only code inspection is consistent with retaining decoded r02 frames outside windows; this review did not independently compare every output frame. Compression may change encoded pixels. e08/e09 and the remaining test/acceptance sequence stay outside all windows. Independently compared r02/r03 script.txt,loi-doc.txt,loi-phu-de.txt hashes: all three byte-identical.

**Residual P2:**6459–6736 remains9.233s of broadly similar full-frame scrolling footage with a shared boundary/source offset change; it is semantically admissible generic reading/phone context but less varied than the native ending. It is not evidence for sales, memory identity or financial results. Short0.8s remote and0.833s room inserts also provide context rather than a complete process. These are disclosed pacing limitations, not new must-fix findings from this bounded review.

**SHIP FOR THIS BOUNDED SEMANTIC/CROP/COMPOSITION SCOPE:** no remaining P0/P1 identified in the reviewed v2 samples and map. This closes the earlier local source/occlusion/timing findings; it does not grant whole-film aesthetic approval or release clearance. No full AV playback/listening, final mux decode, loudness/true-peak measurement, all-frame branding inspection or independent final audio-identity test was performed here. Final MP4 QA/audio verification remain the parent's production checks. Only SEMANTIC-REVIEW.md was modified by this reviewer; old evidence and revisions remain intact.

## r03 final-MP4 sample closeout

Viewed all60 exported-MP4 samples in qa/final-live-1/2/3.jpg (written20:40:16–17). The20windows retain the corrected remote crop, sharper board inspection, list-screen phone footage, continuous visible owl in these samples and non-obstructing small AI inset. No regression or new actionable P0/P1 identified in these final samples. Earlier findings remain explicitly closed within the observed source/composite/final-sample scope above. Minor late-phone repetition remains P2.

Read producer final-qa.json: SHA25687730f4806f2e859db05efb4a9a5af75225af028f95656378ef96f505330916c,1920×1080p30,7103frames/236.766667s,fullDecode=true,−16.1LUFS,−4.8dBTP,owl bright-interior comparison7103frames/0over28threshold. These are producer-reported technical measurements read by this reviewer, not newly run independent measurements or full AV listening. Bounded semantic/crop/composition verdict remains **SHIP**, not user aesthetic approval or all-frame logo clearance.

The subsequent direct instruction requests isolated r04-subtitles: remove repetitive “minh họa” text, add Vietnamese burned captions, retain real report attribution/page/units, footage/timing/voice. That explicit request supersedes the prior no-burn rule for r04; do not keep a no-burn or repetitive stock-label requirement as an r04 blocker. This r03 review remains historical and complete. No r04 artifact existed at this closeout, so no r04 review file was created and no r04 layout pass is claimed. When actual r04 samples exist, assess subtitle readability/timing and non-occlusion of owl, actions, figures and source footer there.

