# Samsung r02 — actual proof review

**Verdict: two concrete P1 continuity repairs remain.** The earlier money/order model failures are resolved in the inspected samples; do not reopen them. Timeline is 7,103 frames / 30fps = **236.7667s (3:56.77)**, 86 shots. No padding towards five minutes and no further narration rewrite requested.

## Evidence and version boundary

Inspected `qa/overview-current.jpg` (all 16 scene samples), `qa/proof-action-strips.jpg` (29 frames), selected full-size evidence/money/order/receipt stills, and the action-specific stills for e03, e06, e07, e12 and e13. Also decoded selected frames directly from actual proof MP4s in memory: e08/e09/e10, twelve timestamps each; then twelve timestamps from the **new** e12 proof. No production files or extracted-image files were written.

Latest source checked: `cinematic/src/samsung-energy/index.tsx`, SHA256 `79c7a8fb893c04f2aaa7ef2c3a5c12c5630e54ce8720432ce0c055e7a9e07909`. New `renders/proof-e12.mp4`: modified 19:41:48 +07, 2,060,926 bytes, SHA256 `0ba28fa68d051269d83026c7871aaf093a7b031cbb865b0bd9bba7fe2dd97a90`. Its receipt is below the face. The old e12 overview, action stills and original 29-frame sheet show the former face overlap and are **stale for that defect**. They are not evidence that the latest face-position fix failed.

This is sampled visual/transition review with source and timeline checks. It is not continuous playback, listening, full-film approval or final-master QA.

## Remaining P1

### 1. e07 discards the HBM stack exactly when showing its benefit

**Observed:** `renders/e07-stack-1.8.jpg` shows four assembled layers and their connections. `e07-bandwidth-0.1.jpg` removes those layers/connections, returning to the plain green block while opening four paths. Timeline cut: **e07 local 6.7667s / master 93.1000s**. `Feed` only draws layers when `mode==='stack'`; the bandwidth branch excludes them.

**Why it matters:** the explanation builds a particular object, then replaces it at the consequence. The viewer cannot follow “this assembled memory now supplies the processor” through the cut. This is an observed prop-state break, not an objection to the finite-packet repair.

**Small repair:** keep the assembled stack and connections in the bandwidth view, already settled; change only the delivery/work-completion state. Do not replay the assembly.

**Acceptance proof:** last stack frame → first bandwidth frame → completed task, with the same memory object still assembled and no reset of completed construction.

### 2. Latest e12 extraction lifts clear, then cuts back across the socket

**Observed on the new MP4:** at local **5.78s**, chip is lifted above the socket; at **5.95s**, it is descending across the upper-right socket area; at **6.05s**, it overlaps the socket's right outline before passing to the customer. Master times are **168.68s, 168.85s, 168.95s**. The face overlap is fixed, the pass indicator persists, and ownership changes to the customer; those earlier defects are not repeated findings.

**Source mechanism:** after lift reaches 1, `x=1190+200*handoff`, `y=485+295*handoff`. At `handoff=.25`, centre is approximately (1240,559). Even the chip body alone extends x1185–1295 / y504–614, overlapping the socket x1105–1275 / y555–700. Lifting first does not prevent re-entry when the subsequent move lowers too early.

**Small repair:** lift → move horizontally clear → lower into the receiving hand. Keep its lower edge above the socket until its left edge clears the socket's right edge; include the pins, not only the body. Then lower to the existing safe receipt position. Preserve the passed screen, same chip and ownership change.

**Acceptance proof:** dense frames from local 5.7–6.5s, plus the accept→settled seam. Chip clears the socket throughout and finishes at the customer's hand without hiding the face. Inspect the corrected path in the new rendered proof, not the stale strip.

## Findings closed in the sampled evidence

- **e08:** actual proof local 2.4/3.7/4.3/4.7/5.59/6.91s shows three starting trays, successive palm contacts, fulfilled slips, empty stock and the fourth customer retaining the sole pending order. No tray reset across waiting/price-power in inspected frames.
- **e09:** local 5.1/7.9/9.0/11.35/11.4/14.5s preserves the three-chip lot and cost80, with remainder20 becoming40. Added coins stay settled through result; no second addition observed. Intermediate counter values are illustrative animation, not Samsung measurements.
- **e10:** local 3.57/4.0/4.2/4.4/6.6s transfers an existing full coin plus half coin, ending visibly at cost95 / remainder25. No thirteenth coin. Bill actor is now Chị Tằn.
- **e12 latest:** sampled 4.8/5.3/6.5/7.2s retains the passed indicator and the same chip into the settled receipt; the customer receives below the face.
- **e13:** inspected withdrawal/decline stills retain withdrawn orders and show the conditional price/remainder decrease. No replay asserted from the old source.
- **Evidence/labels:** sampled annual, DS, MX/NW and Q3 pages show the intended boxed number, period, measure and source/footer. No accidental debug/non-Vietnamese authored heading found. Original-source English and unit notation are evidence, not leaked UI. No all-frame logo or text-cleanliness certification is implied.

## Known work in progress, kept separate

Delivery arm stretching in the original proofs is acknowledged by main. The corrected e03 action stills show the closer anchors; they do not prove smooth ownership/contact through the whole revised motion. e06 duplicate workers remain visible in the inspected old stills and source; main has already committed to removing the extra. These are existing tracked repairs, not newly discovered P1s. Verify their new rendered intervals before closing them. Finite feed motion is present; this review does not reopen the old modulo-loop finding.

Only the two P1s above are new actionable findings from this pass. After bounded repairs, recheck those seams and the known arm/worker corrections, then continue the established full-film verification. Saving this review or passing these sampled proofs does not establish user aesthetic approval.
