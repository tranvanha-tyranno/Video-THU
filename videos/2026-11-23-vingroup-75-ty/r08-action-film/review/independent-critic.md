# Independent critic — r08 action film

**Verdict: one more pass. Do not start the full master from these proofs.** There are meaningful transfers, recording operations and receipt-date changes, but the causal sequence still resets important states, and parts of the ending remain a moving-document presentation. The 111-shot count earns no quality credit. This is an independent visual critique, not user approval.

## Review scope and version boundary

Read TREATMENT.md, the complete shot-manifest.json and timeline.json, r07-directed/EVIDENCE.md, video-director/SKILL.md and references/quality.md, and the project video-toolkit inventory. Examined all supplied moving-*.jpg and look-*.jpg. Independently decoded the five requested MP4s with OpenCV and inspected fresh extracts throughout each complete interval at 0.5-second spacing, including their last frames; inspected native-size selected frames and 0.1-second strips at s01 6.0–7.8, s15 4.8–6.8, s20 7.2–7.8 and 11.2–11.8. Also inspected a 360-pixel-wide reduction.

After the main agent's update, decoded and inspected **fresh s07 and s15 again**, across their complete intervals at 0.5-second spacing. These supersede the earlier s07/s15 sheets for current conclusions. Read current actions.tsx/core.tsx to distinguish subsequent source changes from rendered results. No renderer, script, sound or production asset was edited; temporary extracts are outside the batch in `C:/Users/tyranno/AppData/Local/Temp/r08-independent-tobdrazx/`. This report is the only project file written.

| Proof | Film start | Duration / frames | SHA256 of reviewed MP4 |
|---|---:|---:|---|
| s01 | 0.000 | 16.000 / 480 | bc94944455cc1e5c47afb45a7d762c19dc1c5b54b67fc86af2d08f5d1e42e426 |
| s07, refreshed | 80.633 | 14.033 / 421 | 5ff3a5d30755f8c99e87a268b54c1fc221384c742a9dd4d8050c02fd03580ff8 |
| s15, refreshed | 193.900 | 18.100 / 543 | 5c904e99c6c06eb67d426c571c39d9e0c7deae5c577df082354ec5d1c5ba79bf |
| s20 | 274.100 | 15.967 / 479 | 3a1dc77ab2587850b0730c8ae63cd6971e86c8aeaf0a6f60482430341c7f6707 |
| s24 | 341.267 | 10.033 / 301 | e68b7e69d566b78263fe38f441e2c65242acdcb944a74ae0a45e66a55af78c99 |

All five are **1152×648, 30 fps, horizontal 16:9 draft proofs**, not 1920×1080 masters. Their combined duration is 74.133 seconds, approximately 21.1% of the 351.3-second plan. Complete-interval sampled inspection is not continuous AV watching/listening or an every-frame visual examination. No independent audio listening, loudness, sync, exact-mix comparison, all-frame owl test or exhaustive logo scan was performed. Main retains responsibility for other scenes and technical QA. I did not inspect the refreshed s23 proof.

**Coordinates below are approximate native-proof pixels, origin top left.** Multiply by 5/3 for intended 1920×1080 placement; those scaled coordinates are not observations of a master. Times are proof-local unless a film time is explicitly given. Frame indices are zero-based at 30 fps.

## Muted message and scores

From the frames alone: **Vingroup's 75.8 billion per day is an H1 2025 interest-and-issuance-cost average; recording costs, holding cash and paying by a deadline are different things.** This matches the treatment's intended message. The deadline demonstration currently contradicts its own delayed-receipt state at the next cut, which weakens that match.

| Rubric axis | Score | Evidence / limit |
|---|---:|---|
| Hook | 8 | s01 frame 0 already names Vingroup, 6T2025, 75.8 and the precise measure. A brief opening read is justified; the photo/underline is not itself causal animation. Exact contrast and master typography floors unmeasured. |
| Clarity | 6 | June recording / July payment is understandable; s20 7.467 resets the late receipt to before payment, defeating the mechanism. |
| Readability | 5 | s01 6.0–7.1 has colliding numeric labels; daily-shot footer labels overprint; phone reduction loses essential qualifiers. |
| Motion quality | 6 | Refreshed s15 genuinely adds floor slabs; s07 has visible writing and payment. Empty crane movement, document drift and generic line-writing remain overused. Subframe easing not assessed. |
| Rhythm / variety | 5 | There are clause cuts, but s07-05 spends 4.8 seconds on a generic building/page/stamp and s24-03/04 repeat the same sliding-document action. |
| Composition / look | 6 | Consistent cream/navy and clear money emphasis; small moving documents and fixed title/mascot/footer framing recur. Crane/title overlap in refreshed s15 is already changed in source, awaiting new pixels. |
| Continuity | 4 | s20 rewinds receipt/time; refreshed s15 visibly loses floors across cuts. Same explanatory objects need persistent state. |
| Truth / semantic honesty | 6, provisional | Period and illustrative labels are visible; no script-fact rewrite requested. Visual time resets imply a different financing situation. Full source/crop verification is outside these five moving proofs. |
| Sound sync | Unverifiable | input-lock.json records identical old/new mix SHA256, no regeneration and no time stretch. That is a production receipt, not this critic's verification of the encoded audio. Preserve the pinned r07 mix. |

## Ranked blockers and precise fixes

### P0 — s20-03 → s20-04 erases the cash-timing problem

**When:** local 7.40 → 7.50 seconds, frames 222 → 225; cut at 7.467; film approximately **281.567 seconds**. Dense strip `dense-s20-7.2.jpg`.

**Pixels:** immediately before the cut the receipt coins are near x=934, y=213, clearly **right** of the fixed red deadline x≈663. At 7.50 they jump to x≈546, y≈213, **left** of that same deadline. The blue time cursor also jumps from x≈1037 to x≈288. Reserve money then travels toward the invoice while the ordinary receipt is now depicted as arriving early. This is not a cosmetic discontinuity: the reason reserves are necessary disappears.

**Mechanism:** current `Dates` gives `late=true` only to delay/recap-time, not reserve; each shot also starts its own progress/time sweep. Thus the current source still contains this defect, independently of the stale final asset-not-cash shot.

**Fix target:** carry the delayed receipt's final x position into s20-04, keep the original payment deadline fixed, and place the reserve-funded payment at that deadline while ordinary receipts remain to its right. Once paid, change the invoice's state visibly rather than retaining an unchanged due slip. If comparing alternatives, explicitly distinguish the alternatives and reuse the same late-receipt starting state. **Do not merely retain moving packets or add another headline.** Check frames immediately on both sides of 7.467 and the completed payment. The ordinary receipt must never return to the early side without an explicit scenario reset.

### P1 — refreshed s15-03/05/06/07 repeatedly dismantles the same building

**When:** materials 3.333–6.867; build-due 8.433–11.467; obligations 11.467–13.667; construction-model 13.667–18.100. Film cuts at approximately **202.333 and 207.567 seconds**.

**Pixels:** refreshed `current-s15-1.jpg` shows a tall slab structure around x≈500–790, y≈205–470 during materials, then only a shorter stack around y≈320–470 at 8.5. `current-s15-2.jpg` shows the tall structure through obligations, followed by a shorter stack again at 14.0 that grows back. These are genuine floor-placement changes, so the old “window fade only” criticism is withdrawn. But they read as repeated rebuilds, not one advancing project.

**Mechanism corroborated by source:** materials/obligations use .74; build-due restarts at .45; construction-model restarts at .40. The spoken clauses introduce continuing obligations and limits, not demolition or a rewind.

**Fix target:** preserve the last erected slab state across each of these cuts; keep the building incomplete while additional slabs develop monotonically, or deliberately change viewpoint without changing progress. For the final scope caveat, retain the existing incomplete building instead of restarting construction. A comparison/replay needs a visible reason. The acceptance check is retained floor identity/count across each seam, not total moving-pixel percentage.

### P1 — s01-03 has unreadable, overlapping financial figures during the split

**When:** local **6.0–7.1 seconds**, especially 6.5, frame 195; film time is identical. Native still `s01-t6.5.png`, dense strip `dense-s01-6.0.jpg`.

**Pixels:** roughly x=490–785, y=242–305: `12.650,399` collides with the emerging `1.066,159`; their gold labels overlap below. The tall stack also intrudes on its own gold label. The initial total becomes the interest component before the second figure has separated spatially. A muted viewer cannot read two distinct components during this transition.

**Fix target:** separate the physical stacks first with numeric labels hidden or anchored at their final, nonoverlapping positions, then present the two complete values once separated. Keep labels outside the maximum coin-stack silhouette and hold both clean final values for the available reading beat. No frame may display two overlapping quantities. Preserve the exact narration and duration; use the existing 5.467-second shot budget.

### P1 — s07-05 and s24-03/04 still substitute document motion for the spoken action

**When:** s07-05 **9.233–14.033** (film 89.867–94.667); s24-03 **3.800–6.000** and s24-04 **6.000–10.033** (film 345.067–351.300).

**Pixels:** refreshed s07 10.0/11.0/12.0/13.5 shows the same building and page: lines are drawn, `KHÔNG SUY THÊM` stamps on, then the composition holds. There is no visual distinction between the illustrated timing difference and the unexplained remainder. In s24 the document moves left-to-right over the same dusk photo, restarts left at 6.0, writes generic lines again and stamps `HẸN GẶP LẠI`. At 9.5 the tiny document occupies approximately x=845–955, y=342–486; the unchanged lamp/mascot sits around x=40–150, y=490–610. The narrated lamp line has no new lamp interaction. These are moving props on title/photo layouts, not the requested development of meaning.

**Fix target:** for s07, keep the already-recorded June item and its July payment linked, then visibly restrict that one example from explaining the whole difference—for example isolate the demonstrated item while the unexamined remainder stays distinct. Keep the scope wording. For s24, let the viewer's question lead to a selected report page, then a purposeful host/lamp action carrying the existing farewell. A brief settled ending read is fine. Remove the second generic page-writing traversal. **Do not solve these with more text, faster pans, owl pose swaps or another underline.**

### P1 — labels that explain the mechanism are too small or overprint

**When / pixels:** s01-02 at local 3.0–4.5, lower central y≈518–530: red `Phép chia không tạo ra hóa đơn trả tiền` intersects the vault's `TIỀN SẴN CÓ` label. This remains in current Daily source. At s01 8.0 the small interest/fee labels carry the distinction but are much smaller than the quantities; the interest label is partly covered by the tall stack. At s20 7.5, the reserve vault around x≈220–360, y≈365–480 covers the `TRẢ`/left-axis area. The 360-pixel reduction makes source/unit/illustration microtext effectively texture rather than a reliable read.

**Fix target:** allocate separate vertical bands to vault captions and explanatory text; ensure geometry cannot cover terms or axis labels. Make the measure and units readable beside each principal value at 360 pixels wide. Keep source detail as supporting evidence, but do not rely on microtext alone to distinguish stock/modeled transactions from actual Vingroup activity. Verify native proof and master-size frames, then the 360-pixel reduction. No claim here that every source line must be headline-sized.

## Changes already resolved or awaiting rendered verification

- **Resolved in refreshed s07 pixels:** recording-only TwoLedgers now holds cash constant; no payment packets. Withdraw the earlier criticism that this operation itself pays cash. Preserve this correction. s07-03 still visibly sends money to a recipient and reduces the vault; that is an appropriate bounded action for the July clause.
- **Resolved in refreshed s15 pixels:** `KỲ SAU MỚI TRẢ` invoice appears during materials around local 5.0–6.5; genuine slab placement develops build-due while remaining incomplete. Withdraw “invoice absent” and “building only changes windows.” The retained invoice plus continuing obligation is useful.
- **Source-only crane correction:** current Project calls Crane at y=330 while the headline is y=248. The refreshed proof still shows the earlier overlap. Treat this as awaiting pixels, not as an unfixed source omission. Recheck the entire crane sweep against the title after rerender.
- **Source-only s20-05 replacement:** current routing uses a dedicated AssetNotCash with an actual Ocean Park image, a sparse vault and an invoice marked due today. The reviewed s20 proof still shows the older timeline/X version. Do not present that old final-shot appearance as the current implementation. Its replacement needs rendered crop/readability review; it does not resolve s20-03→04's separate receipt reset.
- **NewDebt, CustomerDelay and handover source offset:** changes are visible in current source and match the main agent's described scope. Their current moving pixels were not part of these five proofs, so no independent pass/fail is assigned. No request to redo the unchanged script facts.

## Additional cautions, not invented blockers

The materials truck and empty crane do not visibly attach to or unload a specific carried object in the inspected samples. With the new invoice and material state, the passage has substantially more meaning than before; connecting those contacts would improve it (P2), but this report does not demand realistic physics or call the entire scene static. Similarly, s15's actual construction footage is appropriate context for “a construction site”; its label expressly avoids implying a Vingroup transaction. Do not remove relevant real media merely to simplify QA.

The s03 look proof shows an actual boxed report figure rather than an invented evidence card, which is the right direction. These stills do not verify all current-period columns, units, source pages or moving evidence reads across the full film. Main must finish that assigned inspection. No obvious inserted logo was found in the sampled proofs; editorial text naming Vingroup is not itself an inserted corporate logo. Intrinsic marks, full-frame owl continuity and exact expression-sheet provenance still need the main checks.

Do not modify the pinned r07 narration/mix, generate another aspect ratio, or start paid media generation in response to this report. Fix the causal states and the identified visual reads within the existing timing, rerender the affected proofs, and recheck the cited seams/windows. A short source-evidence read or final settled poster is legitimate; prolonged generic writing, drifting objects and restarting timelines are not substitutes for the requested action film.

**Single weakest current proof shot: s20-04, local 7.467–11.467, because its receipt-date reset visually removes the problem the reserves are supposed to solve. Final verdict: one more pass.**
