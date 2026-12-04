# Independent visual QA — 23 November 2026

**Result: two must-fix findings in the inspected stills (20 and 23).** Report only; renderer, content, audio and running export were not changed.

## Evidence and coverage

Opened all **36 actual rendered PNGs individually with `view_image`**, not just contact sheets or file counts: `01–06`, `06b`, `08–36` (there is no `07` in this timeline). Reviewed files are `qa/stills/*.png`, modified approximately **20:59:53–21:00:12 local time** on 23 November. Read `timeline.json` and `research/FACTS.md` to compare the visible labels, numbers and intended explanation.

Also opened the three bundled source crops directly with `view_image`: `render-bundle/public/vingroup-20261123/{expense,paid,cfo}.png`, corresponding to scenes 04/08/17. Enlarged a crop of rendered scene 20 in the OS temporary directory to confirm clipping.

## Must fix before visual sign-off

| Scene | Concrete observation | Why it matters / proposed correction for a later authorized revision |
| --- | --- | --- |
| **20** (scene starts 04:31.3) | The upper edge of **“−93.033,873 tỷ”** is cut off horizontally at the top of the city illustration's label area. The enlarged rendered crop confirms truncated numeral tops and the accent above `ỷ`; this is not merely small type. | A principal financial amount is visibly cropped. Move the label down or provide more vertical room in its SVG/layout. Preserve the minus sign and exact value. |
| **23** (scene starts 05:11.9) | **“VAY − TRẢ GỐC ≈ 52.309 TỶ”** sits immediately below the **coral left-pointing repayment arrow**, from business to bank. | Local FACTS/timeline give 130,466.811 − 78,157.850 = **+52,308.961 billion VND**, a net loan inflow. Association with the outgoing arrow suggests the opposite direction. Place the positive net figure separately or associate it explicitly with a net arrow into the business. Keep gross repayment distinct. |

Both findings were reported immediately in chat. They are findings in these sampled stills; the final MP4 has not been inspected.

## Priority scenes and source checks

- **06:** January–June cards show 31/28/31/30/31/30 = **181**. Payment illustration is expressly labelled illustrative; no overlap with owl or footer observed.
- **06b:** Yellow interest section is about **92.2%** and coral issuance about **7.8%**, consistent with 12,650.399 + 1,066.159 = 13,716.558 billion. Interest-only average ≈69.9/day matches FACTS. Minor spacing issue: the long diagonal arrow begins very close to the underside of `1.066,159`; give it more separation in a future pass.
- **21:** Waterfall steps have coherent directions and endpoints. Rounded display reconciles: **42,582 + 70,749 − 93,034 + 53,904 + 559 = 74,760**. FX is +559 rounded, consistent with 558.894 billion in FACTS. Units/rounding note is visible; no label collisions observed.
- **28/29:** Hypothetical status and exclusion of other costs are visible. Initial investment −100, year-one interest −10, year-two receipt +120, principal −100 and interest −10 support the stated total break-even model and the intervening liquidity gap. No duplicated year-one interest at year two or arithmetic mismatch observed.
- **32:** All three checklist items fit, including `Lịch gốc + lãi`; numbers/connectors, title, owl and footer do not overlap.
- **34:** Visible **9T2026 / chi phí đi vay / 28.830,387 tỷ** matches local FACTS. Footer explicitly says unreviewed and different label/period. The sampled still contains two bullets; it does **not** establish whether the third “khác kỳ” bullet appears later.
- **04/08/17 source crops:** Target row names and current-column values remain visible: **13.716.558**, **(12.085.142)** and **70.748.727 million VND**. Their enlarged figures correctly convert to **13.716,558**, **12.085,142** and **+70.748,727 billion**. Scene 08 uses the cash-outflow magnitude with an explicit paid-interest label. Original year/unit headers are outside these crops; the rendered overlay supplies them. No target numeral is visibly cropped; paid/CFO scans are softer than the typeset labels.

## Other observations and limits

No additional headline/number/mascot collisions or frame-edge loss were apparent in the other inspected stills. Scene 25 uses visibly larger payment dots on the lower row despite the “same debt” premise; this can imply a different amount, so treat dot size as a secondary ambiguity, not verified quantitative encoding. Scene 13's bank icon for “Hoạt động khác” could suggest a banking subsidiary; it is generic symbolism, not evidence of the group's business scope.

The owl is visible in every sampled still. This does not prove uninterrupted presence. Scene 33 shows only the first comparison bar; 24/26/34/35 also contain partial reveals. A single sampled frame cannot establish a missing later element, reveal timing, full-scene motion, clause synchronization or sustained readability.

This was **still-image visual QA only**: no continuous playback or listening, no final-MP4 validation, no independent fresh verification of filings, and no claim of user approval or production readiness. The report applies to the reviewed still versions; later replacements require reinspection.

## Addendum — corrected stills, 23 November 2026

**Both original must-fix findings are resolved in the two corrected stills inspected.** Opened `qa/repair-20.png` (modified 21:21:48 local) and `qa/repair-23.png` (21:22:14 local) directly with `view_image`, each at **1920×1080**. Original findings above remain as the review history.

- **20 — clipping fixed:** `−93.033,873 tỷ` now shows complete numeral tops, minus sign and Vietnamese diacritics, with clear space above it. The `Dòng tiền đầu tư thuần · 6T2025` line is fully visible beneath it. No collision with the headline, crane, owl or source footer observed.
- **23 — direction fixed:** A separate **`+52.309 TỶ`** figure and `CHÊNH LỆCH HAI DÒNG VAY / TRẢ GỐC` caption sit above a single teal arrow pointing **from bank into business**. The former outgoing repayment arrow is absent. This correctly conveys the positive net loan inflow, rounded from **+52,308.961 billion VND**. The additional captions distinguish financing from revenue and from total financing cash flow. Numbers, captions, diagram, owl and footer are legible and do not overlap.

**No remaining must-fix issue was observed in these two images.** This addendum does not recheck the other city scenes following the reported shared-baseline change, the six rerendered intervals, merge boundaries, narration/timing preservation or the final merged MP4. Those production steps were reported by the parent production agent, not independently verified here. No source files were edited; this remains still-image inspection without continuous playback, listening or user-approval claims.
