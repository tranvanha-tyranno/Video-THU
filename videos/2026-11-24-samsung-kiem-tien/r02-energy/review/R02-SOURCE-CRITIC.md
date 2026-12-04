# Samsung r02 — independent source critic

Snapshot: 24 November 2026, approximately 19:30 +07. Read current `cinematic/src/samsung-energy/index.tsx` (SHA256 `78d0d3610d2cefca4356a921a389337fd05ee678a7dcc5754a1078fd6505ad8a`), `art.tsx`, the corrected content and shot builder. Line numbers refer to this renderer snapshot. Only this review was written. No production edits, TTS calls, renders or playback. No new script rewrite requested; targeted factual fixes are present. This supersedes earlier source findings where explicitly resolved below, not the need for actual proofs.

**Verdict: source pass still needs the concrete repairs below.** The physical coin direction and shared delivery clock improve the causal model. They do not yet guarantee consistent states at phase boundaries.

## Must fix

1. **P1 — e09/e10: the extra money re-enters, and rising costs create a thirteenth coin (`Money`, line 29).** `rise` now interpolates revenue correctly and the lot stays unchanged. However, for every raised view, coins i10/i11 still use `go(t,.25+(i-10)*.22,.5)`. Thus `margin-result`, `bill` and `cost-rise` replay their arrival with local t reset. `cost-rise` leaves eight cost coins and four profit coins in place, adds a separate coral coin and labels the bins 95/25. The holdings never become those amounts. At the opening question the split also runs before “Cùng một lô”, then runs again in `margin-base`.

   **Repair:** a question state without the solved split; one base split; one addition; settled result/bill; then transfer existing value from profit to cost. Show `20 → 40` at the decisive reveal, keeping 80 fixed. Give coins an explicit consistent value or split/proportional representation so a transfer of 15 is possible. Do not represent opacity as part of an accounted amount. Preserve `120 = 95 + 25` after the transfer. The invoice now exists, but its endpoint (1180,540) is far from the character's default hand, and `bill` uses the buyer whereas `cost-rise` swaps to the wife. Put Chị Tằn in the invoice beat and have the invoice actually meet her hand/desk; preserve that actor through the cost action.

   **Proof:** base split → raise → result → invoice → cost-rise in one running excerpt. Every monetary unit exists once, final holdings agree with the labels, and no incoming coins replay at any cut.

2. **P1 — e12: requirement, installation and acceptance repeat/reset the process (`Install`, line 34; dispatch line 58).** `spec` and `install` both call the same automatic installation/test routine. The requirement beat can already finish the test, then `install` starts it again. At `install → accept`, the chip stays seated at (1190,630), which is good, but `pass` resets from 1 to `go(t,.05,.35)`, clearing/replaying the completed test. Both characters' hands track the same chip throughout acceptance, so the receiver appears to hold the still-installed part before the handover begins. Extraction then slides the chip right through the socket's edge rather than lifting it free. The following `deliver` introduces a tray and different anchors instead of preserving the accepted chip/receiver.

   **Repair:** `spec` holds an uninstalled part plus the actual requirement; `install` seats/tests it once; `accept` inherits the passed state and adds customer confirmation. Lift the same part out, transfer support between hands at a declared contact and retain its identity into the next view. Do not clear the passed indicator at the seam.

   **Proof:** requirement → installation → completed test → confirmation → extraction → handover, with no repeated insertion, backward progress, double ownership or change of prop.

3. **P1 — e08: inventory continuity works, pending-order continuity does not (`Orders`, line 27; shared clock line 52).** The common clock carries delivery progress across `shortage/three-deliveries/waiting/price-power`; three physical trays leave the shelf once. Receiver palm centres approximately (693.6,702.64), (1053.6,702.64), (1413.6,702.64) match tray centres (693,702), (1053,702), (1413,702). Keep this. But all four order slips remain unchanged after the three completed deliveries. The fourth person's slip is at (1620,330), while their hand is near (1667,792): the claimed “giữ đơn chờ” is not shown. The plus/cross marker has no clear waiting meaning.

   **Repair:** fulfill/remove/mark each of the first three orders at its own contact, leave exactly the fourth order visibly pending and held or attached to that customer's request. Preserve the empty shelf and all received trays. Do not reset inventory to make the pending beat more active.

   **Proof:** one initial inventory of three, three hand contacts, zero stock, one pending order. Check the real voice clock: deliveries start .9s after “Ba khay phù hợp” and finish 2.28s after it, so their completion relative to “Ba khay giao hết” must be inspected once alignment exists, not assumed.

4. **P1 — e13: withdrawal replays and the price/profit consequence is absent (`Orders`, line 27).** `withdraw → cycle-drop` resets local t and repeats the removal of the first three slips. `cycle-drop` draws no price or profit decline. The conditional narration is now sound, but its named consequence has no visible event.

   **Repair/proof:** persist withdrawn orders and the unsold stock, then show price pressure and a smaller remainder on that same hypothetical transaction. Nothing should reappear to be withdrawn again; do not present cancellations or numerical decline as Samsung data.

5. **P1 — known e06/e07 pipeline work remains necessary (`Feed`, line 26).** The actual worker analogy is acknowledged as planned, so this is a tracked implementation gap, not a request to change narration. Also repair the task clock: plain feed reaches 100%, bottleneck resets to .42, repeated bottleneck phases reset again, and stack already finishes on four lanes before bandwidth starts a new progress cycle. `%1` still recycles blocked packets.

   **Repair/proof:** one worker/task receives a finite batch, genuinely waits for input, then completes after the supply path improves. Carry its unfinished/completed state through the matched CPU view. Layer stacking/four paths illustrate HBM; they do not constitute a literal technical layout or prove that stacking alone raises profit.

6. **P1 — named actions need a physical cause (`Factory`, line 32; `Delivery`, line 23).** `button` still has no button or press target. `order-in` draws its slip on a different trajectory from the hands, which follow the tray coordinates instead. These remain headings/gestures in place of promised interactions. Draw the press/contact and delayed output; bind paper contacts to the paper's actual path. Keep the two operations short, with observable consequences.

## Resolved or bounded findings

- `latest-result` now keeps the Q3 evidence/107.4 (line 60); the wrong Q1 aftermath is resolved at source level.
- The 1.08× crop places `Note` baseline at y1068.96, rather than below the frame. The right anchor can reach x1915.4, leaving little margin. This is now an export legibility/safe-margin check, not the earlier certain clipping defect. An automatic alternate crop remains insufficient evidence of energetic pacing.
- No accidental English/debug labels found in the authored visible headings/notes. `AI`, `HBM`, company names and original-source English/unit text are intentional; do not translate or alter report evidence. No claim is made about OCR/logo cleanliness of unseen exports.
- `source-pair` now uses half the phase duration rather than 1.8s, but that is still not a word-aligned source switch. Confirm the annual number finishes while its annual page is visible. The second appearance of latest evidence also restarts its entrance; preserving the settled page would make the result seam clearer.
- `OffthreadVideo` sits inside a `Sequence` keyed per subdivided shot with a fixed `startFrom`. If a media phase is split, it will restart the selected footage interval at the subshot cut. Carry the phase offset into playback so a real action cannot repeat mid-sentence.

## Actual proofs before a full render

Use the final naturally spoken alignment, with picture, voice, music and SFX. Review running e08 delivery/pending, e09–e10 money, e12 installation/acceptance, plus the pipeline and reverse-market seams above. Keep before/contact/after still strips for conservation, held props and camera continuity. Check all output labels at actual size and source-number/date correspondence. Include beginning/middle/end examples of real action footage, relevant actual photos and causal simulation; the current dispatch still has no actual-photo view outside evidence/owl.

Acceptance is observable: one stock is depleted, one customer waits, the same lot leaves 20 then 40, higher costs remove existing value, and the same tested part is accepted and handed over once. Sound accents must land on those events. No count of shots, coins, poses or impact rings establishes that these actions now read clearly. These proofs remain unobserved in this source-only review.
