# Independent visual review — Samsung

2026-11-24. **Verdict: changes required. Five sampled stills establish a consistent flat 2D palette and visible host, but do not establish working motion, completed actions, AV synchronization or film approval.** Additional action/mechanism defects below remain beyond the repairs already assigned to the main agent.

## Actual scope

- Opened and visually inspected with `view_image` exactly these five files under `renders/`: `s04-0.7.jpg`, `s13-0.7.jpg`, `s19-0.7.jpg`, `s23-0.7.jpg`, `s09-0.42.jpg`. Each is **1344×756**, not the final 1920×1080 master. Filename suffixes are not treated as verified local seconds or frame numbers.
- Read the complete initial `workflows/reference-video/cinematic/src/samsung-film/index.tsx`; reread the changed scene components, routing and evidence logic while the main agent was editing. Initial source SHA-256 `11f8200ca674b40c0d459a9256f7a7258b07506fe7b058d59e570ca6fd16af1a`; later checked source `5d5bf6f9b96049da19c98bd93ff6ecfebf25888bdf98e3869b906ac4986b75a3`. Findings distinguish rendered evidence from source-derived behavior. Later source changes are **not** visual proof of a repair.
- Read timeline metadata, evidence descriptors, and complete scene entries for s04, s09, s13–s15, s17, s19, s21, s23–s26. Timeline SHA-256 `da649bca810f4f14cc1fa311c8db497fc2b24dd12b7ab96b803ac2d218d8d2f5`. It declares 29 scenes, 15,854 frames at 30fps = **528.4667s (8:48.467)**, with s07 and s27 omitted. Did not verify native audio duration or retained takes independently.
- Did not play video or audio; did not inspect other scene images, source media intervals, transition strips, final exports, production licensing, loudness, every owl pose or every frame for logos. No rendered-frame index or exact screenshot timestamp is asserted.
- Only this review file is written. No renderer, timeline, narration or factual-review file is modified.

## What the five images actually show

| Image | Direct observation | What it does not prove |
| --- | --- | --- |
| s04-0.7 | Recognizable shop, buyer and phone; seller's face is largely behind the counter; phone-hand relationship is unclear. Window and shelf take substantial space. | A handoff, payment, planted steps, purchase completion or cost allocation. Contact/head occlusion is already assigned to main. |
| s13-0.7 | Memory block, processor, four data tokens and readable main labels. Owl remains visible. Small technician below is visually secondary. | A task actually waiting, resuming or completing. The repeated room/window is already assigned. |
| s19-0.7 | Correct illustrative endpoint 120 / 80 / 40, same-scale bars and an explicit assumption footer. Floor line cuts through category labels. | Before/after continuity from 100 / 80 / 20, constant quantity of goods, or synchronized change. Floor collision is already assigned. |
| s23-0.7 | Conveyor tray and chip; robot arm ends above/left of the chip; a green tick and an unrelated coral vertical line appear. Heading has dark inherited stroke. | Test contact, measured result, acceptance/rejection, or two separate tray destinations. Heading stroke is already assigned; missing causal action is additional. |
| s09-0.42 | Original MX/NW chart, 1Q26 2.8 OP boxed, original unit and period retained, source footer says PDF p10. No apparent brand emblem in this sample. Large unused space around a narrow chart. | Full evidence readability on a phone or later return to the mechanism. Portrait sizing is already assigned. |

From these frames alone the message is roughly: Samsung's business spans devices and chips; data movement matters; price and cost affect profit; production needs checks. They do **not**, by themselves, demonstrate the complete “one quarter exceeds a year” argument. The opening comparison was not among the five inspected stills.

## Additional P1 findings and bounded repairs

### P1-V01 — s23 never performs the inspected-pass / inspected-fail mechanism

**Scope:** s23, global 379.633–398.233s; `Factory`, including its `inspect` branch. Direct image + source evidence.

The tray simply traverses x510→1450 as a function of whole-scene time. Robot tip ends at approximately (1210,540); the chip body begins around y570 and the tray around y578. The source does not stop the tray under the probe or bind probe contact to the chip. The sampled image shows the separation. After inspection cues the code adds a tick and a moving coral vertical path; **it never diverts a rejected tray**, creates a second result state or changes the chip's status. A tick is not the narrated separation of good and nonconforming output.

**Repair only this action:** introduce explicit tray states `arrive → stop → probe contact → result → route`. Anchor the probe endpoint to one visible chip test point during contact; lift before belt restarts. Use two sequential, clearly illustrative trays: accepted tray exits forward, unaccepted tray goes to a distinct side tray. Keep both destinations visible long enough to register; do not attach a numerical yield or imply this is an actual Samsung test method. Cue the separation at the narration's “khay đạt… khay chưa đạt…” around local 6.88–10.16s, not merely the later generic fourth cue. Keep the existing take and duration.

**Acceptance:** before/contact/after strips plus a moving local 2–11s preview show contact, release, a result and physically different destinations. Moving only the coral line or checkmark does not close this finding.

### P1-V02 — action schedules are tied to paragraph cues rather than the actual narrated event; media can hide the whole action

**Scope:** s04 global 50.000–69.200s; s23 as above; s24 global 398.233–418.100s. Timeline/source evidence, not an AV listening claim.

In s04, the narration selects, pays and takes the phone home in the first ~3.1s, but the timeline schedules the handoff at local 3.76s and card payment at **9.70s**, during the cost explanation. The full-screen still-photo insert occupies local **1.5–5.5s**, masking much of the purchase action. The fourth planned action, costs leaving revenue, is not drawn by `Store` at all. Fixing hand coordinates alone does not fix this mismatch. Similarly, s23 routes its fourth action to 13.36s although the spoken tray separation occurs earlier; s24 schedules testing at 11.1s, after the spoken technician/testing clause at ~6.53–10.46s.

**Repair:** keep locked audio; replace the four generic paragraph events with named clause events from existing word timings. Make purchase and payment visible when spoken; move/shorten the photo insert to a later contextual clause, or show it as a contained cutaway without hiding the active handoff. At the cost sentence, show one bounded revenue-to-cost allocation action rather than replaying payment. Re-time s23/s24 contact/testing/results to their existing clauses. The ASR timings are a starting point; verify against the real take before locking SFX.

**Acceptance:** moving previews spanning each repaired clause show the described action, contact and result while that clause is heard. Inspect both sides of the photo return for changed prop ownership or jumps. No new TTS required.

### P1-V03 — several distinct explanations route to generic activity with no corresponding state change

These are **source-level findings requiring rendered verification**, not claims of having watched the unprovided scenes. The common `Factory`/`Store`/`Demand` implementations do not implement the different actions listed in the timeline. Background variety is insufficient to close them.

| Bounded scene | Missing explanatory operation | Minimum repair |
| --- | --- | --- |
| **s21, 341.400–360.133s**, product mix | `Factory` shows one chip/tray; no distinct demand/product types or allocation. | Use two visually different illustrative order/product types; route a finite batch toward a different mix while keeping batch quantity legible. One operation per beat; no invented actual Samsung unit margins. |
| **s24, 398.233–418.100s**, customer qualification | After the initial 5s media insert, the same robot/conveyor replaces the narrated technician installing into a test system; no slot, system task or customer acknowledgement exists. | Use a single test fixture: technician seats the component at a visible connector, runs one bounded test, then hands the accepted item to the illustrative customer. Reuse the cast; change only this mechanism. |
| **s25, 418.100–436.400s**, internal transactions | `Store` replays chip transfer and a payment card; there is no invoice, internal pair cancellation or outside-customer distinction. | Show two internal desks and one paired illustrative invoice; reconcile the internal pair out of the group view, then retain an external sale separately. No extra fictional consolidated revenue. |
| **s26, 436.400–455.600s**, reversal of scarcity | `reverse` starts with six stationary chips; it disables sold-chip movement and shows “HÀNG TĂNG · ĐƠN GIẢM”. Customers still move toward the counter. Neither replenishment nor fewer orders is enacted. | Start from the prior finite-stock state, visibly add one batch, remove/withdraw some pending order slips, and leave unclaimed stock. A subsequent price/profit compression must remain an illustrative conditional model. |

For s17, also repair chip ownership: three sold chips currently converge on the **same (670,780)** endpoint, overlap, and are not attached to distinct receivers. Allocate each to a hand/tray and leave one clearly unfulfilled order. This is a causal stock-depletion scene, not a token pile.

**Acceptance:** provide before/action/result strips and a short moving preview for each changed mechanism. If those exact operations cannot be seen, the scene remains an illustrated label rather than the requested explanation. Do not solve this with more prose on screen.

### P1-V04 — s09 remains a full-scene static evidence hold after its reading purpose ends

**Scope:** s09, global 120.233–137.733s; `Unit` evidence routing. Image + source evidence.

The correct source chart is useful, but `kind==='evidence'` returns `EvidenceView` throughout **all 17.5s**, irrespective of subsequent cues. Apart from the initial box opacity and owl pose, no buyer receiving a phone, factory return or chip reaching a test bench occurs, despite those actions being listed for the scene. Enlarging the portrait chart does not resolve the static hold or missing clause development.

**Repair:** retain the original chart for the number/group-scope reading, then cut to the relevant device/factory action at the “Quầy máy…” / “Nhưng…” transition, approximately local 9.72–11.22s. Keep the numeric evidence accessible in the source dossier; do not keep a large duplicate number as wallpaper. Maintain owl continuity and the already corrected PDF p10 attribution.

**Acceptance:** preview this complete scene; the evidence is readable while cited, and the action actually changes with the later claim. A decorative zoom of the chart is not an action repair.

## Additional P2 findings

1. **s15 HBM connections and label collision — source-derived.** `Memory` adds stacked diamonds but never draws the promised through-layer connections. New upper layers occupy the existing “BỘ NHỚ” label region and are drawn after the label. Reserve space above the final stack, connect matching anchor points through the layers, then connect the stack to the processor. Inspect four layer-entry frames. Avoid implying literal scale or a specific commercial layer count.
2. **s19 tells the endpoint but gives no visible conserved goods.** The sampled 120/80/40 arithmetic is correct. “CÙNG LƯỢNG HÀNG” is only a headline; the scene contains no batch to preserve. Add one small unchanged tray across s18→s19 and let revenue/cost partition around that anchor. No new crowd, extra labels or generic walking is needed. Keep an explicit, short “Ví dụ giả định” label.
3. **Numeric readability during change — source/timeline concern.** In s19 the value labels are hidden until cue 2 (9.22s) while revenue rises during cue 1 (2.46–9.22s); the 120 and 40 clauses occur before 9.22s. Show numbers when their narrated endpoint lands and hold them, with bar endpoint/value agreeing. Preserve one clear read at a time. The sampled endpoint alone cannot establish this alignment.
4. **Host and supporting actors are very small.** In the sampled stills the owl occupies roughly the bottom-left 100–130px of image height despite a larger transparent image container; the s13 technician is similarly incidental. Assess visible opaque character bounds rather than container dimensions. Enlarge/crop transparent padding modestly and make the required point direction target the active object; retain clearance from labels/evidence. Do not force all 18 poses or replace meaningful action with pose changes.
5. **Grounding/contact still needs a motion check.** `Person` moves the root while both foot endpoints remain at the same local floor height; changing knee angles is not a planted stride. No still proves sliding, but this is a source-level risk. For each short approach, plant the support foot in world space and lift the swing foot, or keep the figure stationary and animate only the purposeful reach. Review only the walking spans, including media returns.
6. **Evidence enlargement must retain context.** s09's rectangle selects the correct 2.8 OP endpoint and retains the original 1Q26/unit cues. Preserve those three anchors when enlarging; do not crop to “2.8” alone. At 360px width the present narrow chart and small original annotations will be difficult to read. Use the original source crop enlarged with the number/OP/period/unit legible together, or the more compact p13 table, updating spoken page if changed. Do not redraw the source as if it were the document.

## Already-assigned defects: observed, not duplicated as new work

The supplied s04 still has seller-face occlusion and unclear contact; s23 has inherited heading stroke; s19 has floor-line/category collision; the model/lab scenes repeat the room/window; s13 does not demonstrate a waiting task; s09 has undersized portrait evidence. These match the main agent's announced repairs. Later source contains room variants, moved chart labels and a changed memory progress expression. **None is marked visually closed**, because no repaired still/strip was inspected. In particular, freezing token motion alone still needs a visible processor task waiting and then resuming on arrival.

## Logo, density and review closure

No obvious company logo, wordmark or watermark is visible in these five samples. Ordinary textual Samsung attribution in the source footer is consistent with the brief. Owl/lamp artwork is the required host, not treated as a prohibited channel watermark. This is **only a five-frame observation**, not clearance of other source pages, media crops, intros/outros or the full film.

The clearest sample is s13's two-object relationship; keep that economy while giving the task a causal state. s19's three quantities are justified by the calculation but need a shared goods anchor. s23's extra machine windows, checkmark and coral line compete with its actual missing test operation. Remove unused apparatus before adding more labels. s09 has a scale/context problem rather than excessive text; make its necessary evidence readable, then leave it.

After repairs, re-review the affected moving scenes and transition/contact strips, with the locked narration and SFX. Keep all original stills/takes. Neither the declared 8:48 duration, passing decode, correct arithmetic nor this still/source review establishes approval of unseen AV.

## Inspected still fingerprints

| File | SHA-256 |
| --- | --- |
| s04-0.7.jpg | `34d01d3db3d24e3b72128f09785fcf1eb691bb543970398de8039d22ca8759a6` |
| s13-0.7.jpg | `7d51e2dd3724c33f81cd1adffe390a3cfcfd9f31ba4d2ad30bf4d67643bb8e3a` |
| s19-0.7.jpg | `4bc23f2b661292bb33410fd074e010cda97f283932475308f5cc0ac14fda3915` |
| s23-0.7.jpg | `94b5e727750d951382aa543d2cafb669001855a58c3a6dc6617a07685493af12` |
| s09-0.42.jpg | `dee7c38e9490062f6271e620d9777748b2c796da2986f2ad0c01751302978767` |

---

## Closure addendum — repaired proof sampling, 2026-11-24

**Disposition: substantial bounded repairs verified, with two remaining P1 fixes below. This is still a sampled visual/source review, not approval of the full film or its AV.** The earlier findings remain as history; this addendum gives their current status.

### Actual additional scope

Reread the complete current renderer, SHA-256 `01bc9deedfc9887d114f0a0452045846ed05be2a2019e89ce39780cf4947f455`. Read current timeline metadata and media intervals for s04/s09/s15/s17/s23/s24/s31, plus exact s24 phrase timings; timeline SHA-256 `219919421cf73974c0a5c0b5c391608a46696c460afaa8999633fe34e8291838`.

Opened with `view_image` the actual **1440×1800** `qa/action-contact-strips.jpg`: 18 labeled samples, six each for s04 (local 0, 0.8, 1.7, 2.7, 8, 12s), s23 (1.7, 2.55, 4.2, 7.8, 9.5, 11.3s), and s24 (5.5, 7, 8.5, 10.5, 13, 16s). Also inspected seven **1344×756** stills: `renders/s09-0.7.jpg`, `s17-0.7.jpg`, `s19-0.7.jpg`, `s21-0.7.jpg`, `s25-0.7.jpg`, `s26-0.7.jpg`, `s31-0.7.jpg`.

The supplied strip is described by production as extracted from proof MP4s; I inspected the sheet itself, not the MP4s or their extraction process. Its six samples per scene do not cover every contact, transition frame or continuous path. The s04 local-zero tile shows a preceding scene during the chapter reveal, so it is not treated as a fresh frame of the entire newly added scope component. New host/DS/scope components were read in source; only the sampled s31 host frame was directly inspected.

No continuous playback, listening, SFX alignment or loudness was performed. The reported **108 cues / 17 recorded files** were not independently counted, licensed or heard here. No new HBM final frame was supplied/inspected; see pending item below. No production files were changed.

### Closures supported by the new evidence

| Earlier item | Current bounded status |
| --- | --- |
| P1-V01 inspection missing contact/result/route | **Closed for the basic mechanism at sampled scope.** s23 samples show first tray under probe, probe extended to the chip, release, accepted tray continuing, and a separate coral tray at the branch and side destination. The old unrelated tick/line mechanism has been replaced. Source includes a second probe interval; that second contact itself falls between supplied samples and is not independently visually certified. |
| P1-V02 s04 paragraph timing and hidden purchase | **Repaired in source and sampled states.** `Purchase` uses choose/pay/home word anchors; photo insert now local 4–6.7s, after the ~0–3.1s spoken purchase clause. s04 samples show phone ownership/contact more clearly, card near payment time and a later cost beat. No continuous foot/contact or audible timing pass claimed. |
| P1-V02 / V03 s24 missing install/test/customer action | **Closed for sampled operation.** The strip progresses from a technician holding the component, to a seated component with acceptance, to removal/handoff toward the customer. Current exact word anchors are install 8.52s, test 9.24s, confirmation 10.33s; those refine the earlier broad timing estimates. The 8.5s holding sample is therefore expected, not evidence of a late installation. No intervening test-progress frame is sampled; progression is supported by source and endpoint states. |
| P1-V03 s21 mix | **Generic-conveyor defect resolved.** Four finite slots and two visibly different product types are visible. Source changes a slot's type, keeps four slots and later moves the batch. A single endpoint still does not demonstrate the full mix change or customer receipt. |
| P1-V03 s25 internal reconciliation | **Core conceptual operation implemented.** Source brings paired +/− documents together, fades them out and introduces an external sale. The inspected still shows the pair mid-reconciliation inside a clear group boundary. The outside sale is later than this still and is source-checked only. This is now a reconciliation illustration rather than the old generic checkout. |
| P1-V03 s26 scarcity reversal | **Generic static-state defect resolved at source/endpoint scope.** Source adds three units to an initial three and withdraws order slips; the still shows six units remaining, slips absent and a conditional-pressure indicator. The complete replenishment/withdrawal path was not watched. |
| P1-V04 s09 prolonged static evidence | **Closed.** Current source exits the report at the actual “Quầy máy vẫn quan trọng” anchor; the new s09 still is back in the shop. This does not independently verify the enlarged report's earlier reading interval. |
| P2 s19 goods anchor, label collision | **Closed in sampled endpoint.** The unchanged three-chip tray is now visible, and category labels are clear of the old floor line. Current source uses a short word-anchored revenue change and endpoint numbers. Full numeric/voice synchronization remains unlistened. |
| Small owl / malformed legs / duplicate general text | Larger opaque owl and two-leg figures are visible in new samples, and the prior general title/footer duplication is reduced. This is not a walking-cycle or every-scene typography pass. |

### Remaining concrete P1 fixes before delivery

**P1-C01 — s17 still hides the first two deliveries behind its full-screen media insert.** Current `Orders` transfers items at local 3–4.2s, 5.2–6.4s and 7.4–8.6s, but s17's media occupies **0–6s** and `Unit` returns media instead of the model throughout that interval. Delivery 1 is entirely invisible, and delivery 2 is nearly finished when the model returns. The supplied endpoint correctly shows three different receivers and an unserved fourth, but the finite-stock-to-unserved-order explanation is still partly skipped on screen.

**Bounded repair:** keep the 0–6s media and retime only s17's three deliveries to the visible model, e.g. first 6.2–7.3s, second 7.6–8.7s, third 9.0–10.1s, adjusted against the actual “Hãy theo…” / “khách muốn mua thêm…” clauses. Show stock before the first departure, then individual hand/tray destinations, then the fourth unserved request. Alternatively shorten the media so all transfers can be seen. Do not change the locked take, total duration or other Orders scenes. Verify frames immediately before/after local 6s and one receipt per destination; bounded scene rerender is sufficient.

**P1-C02 — s31 moon obscures the ending headline.** The supplied s31 still visibly loses the end of “HẸN Ở SỰ THẬT TIẾP THEO” behind the gold moon. Source confirms moon center (1510,200), radius 62, overlapping the gold title at baseline y230. Same color makes the overwritten letters disappear; this is an actual rendered readability defect, not an inferred risk.

**Bounded repair:** move the moon away from the title bounds (for example near x1800,y120 if clear), or raise/reposition the complete headline with a clear gap. Merely changing draw order leaves same-color text against the moon. Recheck one new s31 endpoint at delivery resolution. Reuse `HostWorld` carefully: verify the s02 title also stays clear if changing the shared layout. No narration/sound changes needed.

### Remaining P2 / limited verification

- **Order slips obscure faces in s17.** In the new still, the first three slips overlap the upper-right head/eye area. Move each slip above the head or beside the torso, keeping the receiver and held chip clear. The fourth waiting buyer has no visible pending slip; a single unserved slip at that buyer would make the shortage consequence clearer. Keep three delivered units, not a fourth chip.
- **s21 still has redundant explanatory lines.** Title + “PHÂN BỔ NĂNG LỰC → SẢN PHẨM PHÙ HỢP” + long assumption footer compete with the four-slot action. Keep the title and a short illustrative qualifier; let the slot change carry the explanation. This is P2, not grounds to rebuild the scene.
- **Fresh HBM frame still needed.** Source now draws the dashed through-stack overlay after the layers and moves the memory label above them. This addresses the occlusion/draw-order cause in code. A fresh final-render s15 frame after the overlay appears must show the connectors over the actual layers and no label collision. Mark source repair complete, visual closure pending; absence of that sample alone is not evidence of a remaining concrete P1.
- **s09 shop retains a marginal phone/card relationship.** The phone appears beside rather than clearly in the hand in the later shop still. The new word-timed `Purchase` scene is stronger. Do not expand scope unless the continuous s09 scene shows an actual jump or impossible ownership change; a generic shop return after evidence can remain contextual.

No additional definite P1 was found in the inspected stills/strips and current source beyond C01/C02. No obvious logo/wordmark/watermark is visible in these new samples. These statements do not clear unseen media, the complete 8:48 film, listening, physical continuity between unsampled frames or final-file QA.

### New evidence fingerprints

| File | SHA-256 |
| --- | --- |
| qa/action-contact-strips.jpg | `cb4372bdf91182a3bf6fee74140f91eb207c7decb38de1e0eca6cf4e0907a618` |
| renders/s09-0.7.jpg | `3cbd6d6fcc0cb9f66ba7efb92000ba21dbc89d55695dc08204e46ca5b78f41c5` |
| renders/s17-0.7.jpg | `e18736a6346c29466b3c03396a2c1b5ab9ef6f214f2b9d44c16079e2c4d83c38` |
| renders/s19-0.7.jpg | `9faa7a6b6845f9e1e3dda039cd79d6c93fd90cdb7be049e3044487ccd6ad40ad` |
| renders/s21-0.7.jpg | `84556933faad2b8454423499e12abcb86f763dbe1464a32f5266f00acd3c5779` |
| renders/s25-0.7.jpg | `ee402602f4867cc1a18d3f076cefa2a72f157130103f2ccc1ee1eb7a0d76f04a` |
| renders/s26-0.7.jpg | `dce6cb9611a4a5b8a993ff2d0d299179e5acbfacb370a5fe67dd1925ea25bb14` |
| renders/s31-0.7.jpg | `2ee08fbba5ec6608dff4dd7e4c6d20f13a632ebf09ac57e8cdf0d9757d1616e6` |

---

## Final bounded closure — C01/C02 and specified P2 repairs

2026-11-24. **C01 and C02 are closed at the requested source/still scope. No remaining concrete P1 was identified in this bounded recheck.** This supersedes the preceding addendum's two-P1 disposition; it does not supersede its evidence limits or approve unseen full-film AV.

**Actual scope:** reread the current Orders, HostWorld, ProductMix and Memory implementations and relevant routing. Source SHA-256 at recheck: `fb3bb8a5b02d4d66d70b2dd9a48dd97bf4c62d451870e0c343cd57aea380c6a8`. Confirmed current s17 media interval from timeline SHA-256 `219919421cf73974c0a5c0b5c391608a46696c460afaa8999633fe34e8291838`. Opened with `view_image` exactly five additional/current **1344×756** stills: `s17-0.7.jpg`, `s31-0.7.jpg`, `s02-0.7.jpg`, `s15-0.92.jpg`, `s21-0.7.jpg`.

| Item | Closure evidence |
| --- | --- |
| **P1-C01: hidden deliveries** | Source now transfers the three finite items at **6.2–7.3s, 7.6–8.7s and 9.0–10.1s**, wholly after the 0–6s media insert. Source destinations are x717 + 340i, y677, agreeing with the three raised hands to drawing precision. The new s17 endpoint shows one separate chip per receiver and an empty-handed fourth buyer with a pending slip. This closes the deterministic media-overlap defect and endpoint ownership check. Individual receipt frames/continuous paths were not newly sampled, so this is not a claim of watching all three deliveries. |
| **P1-C02: obscured outro heading** | HostWorld moon is now (1790,140), radius 62. The actual s31 still shows the entire “HẸN Ở SỰ THẬT TIẾP THEO” clear of the moon. The actual s02 still likewise shows “MỞ CÁNH CỬA PHÍA SAU” unobscured. Shared-layout collateral check passed in these two samples. |
| **P2: slips on faces / missing waiting order** | s17's four slips are above the faces; the fourth buyer has a visible pending slip and no delivered chip. No face/slip collision remains in this sampled state. |
| **P2: HBM connector visibility** | Fresh s15-0.92 visibly shows dashed vertical connections over the stacked layers, with “BỘ NHỚ” above them and no label collision. The prior code-only pending item is now visually closed for this frame. This remains an illustrative schematic, not a technical scale/layer-count claim. |
| **P2: redundant mix text** | New s21 still retains the four finite slots, removes the middle explanatory line, and shortens the qualifier to “Phân bổ sản xuất · minh họa”. The previously identified text duplication is closed in this frame. |

The stills retain the owl and show no obvious company logo/wordmark/watermark within their sampled bounds. Earlier unsampled walking, s09 marginal prop contact and continuous AV limitations are not silently promoted to passes; none supplies a newly established P1 in this recheck.

The reported full original picture render and running bounded patch renders are **production status supplied by the user**, not independently verified completion here. I did not inspect the assembled patched MP4, keyframe safety, duration/decoding, final sound mix, SFX synchronization, licensing, or continuous playback/listening. No additional approval checkpoint is introduced. Existing production verification should confirm that the delivered file actually contains these repairs, with the original preserved. Only this review addendum was written.
