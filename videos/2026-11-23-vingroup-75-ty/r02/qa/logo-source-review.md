> Closure for final r02: all flagged active sources were cropped or excluded; renderer logos removed. See FINAL-QA.md, final-patch.json, patch-boundaries.json and export-verification.json. The original findings below are retained as evidence, not unresolved final-film status.

# Source-logo QA — r02, 23/11/2026

**Result: source pool is NOT logo-free. Must-fix source branding affects u01/u02/u10/u20/u22/u29 under the placement mapping read in this pass.** Removing inserted OVA marks does not remove these marks baked into footage. No asset, timeline or renderer was edited by this review.

## Immediate patch flags

Coordinates are approximate **(left, top, right, bottom)** in the **1280 × 720 derivative**, origin top-left. Times are derivative-local seconds, not final-film timestamps. Evidence stills are in `logo-review-evidence/` beside this report. Listed times establish observed instances, not exact continuous visibility intervals.

| Asset / current placement | Visible mark / exact sampled instance | Location and evidence |
|---|---|---|
| `construction-cranes-14059249-12s.mp4` / `pexels-14059249`, **u01/u10** | **Rusaniv Residence** repeated sail-symbol/wordmark; **citex** and developer signage. Confirmed at **0.00s**, fence visible throughout the sheet's sampled 0–11.967s. | Bottom fence, broadly **(340, 640, 1280, 720)**. Clear Rusaniv examples **(975, 668, 1045, 695)** and **(1175, 660, 1240, 693)**; citex around **(1080, 690, 1135, 715)**. Evidence `construction-cranes-14059249-12s-t00.00.png`. |
| `pexels-14059249-s012-024.mp4`, **u20** | Same **Rusaniv Residence** / developer wordmarks at **0.00s** (raw source ≈12.00s); repeated fence marks in later contact-sheet samples too. | Bottom strip **(100, 665, 1280, 720)**, clear Rusaniv near **(1010, 673, 1090, 705)**. Evidence `pexels-14059249-s012-024-t00.00.png`. |
| `construction-process-disjoint-12s.mp4`, pool selection; final use not established here | Same fence branding at the second source segment, **6.00s** (raw 14059249 source ≈24.00s), also sampled through 11.967s. | Bottom fence **(100, 675, 1280, 720)**. Evidence `construction-process-disjoint-12s-t06.00.png`. First segment also has the lift-sticker uncertainty below. |
| `auto-factory-wide-4468754-12s.mp4` / `pexels-4468754`, **u02** | **YASKAWA** manufacturer wordmark on robot arms. Confirmed **0.00s** and **6.00s**, with mark positions changing as camera moves. | At 0s upper-left blue arm **(340, 118, 435, 156)**; at 6s center-right dark arm **(805, 208, 878, 250)**. Evidence `auto-factory-wide-4468754-12s-t00.00.png` and `...-t06.00.png`. Bare car shells do not make the surrounding tools unbranded. |
| `vietnam-coastal-city-4388349-12s.mp4` / `pexels-4388349`, **u22** | **citadines** rooftop wordmark, confirmed **0.00s**; signage persists in sampled views while approaching buildings. | Above narrow central hotel **(660, 181, 704, 200)** at 0s. Evidence `vietnam-coastal-city-4388349-12s-t00.00.png`. Tiny additional building signs should not be assumed absent. |
| `pexels-4388349-s012-024.mp4`, pool selection; final use not established here | **citadines** prominent at **11.00s** (raw source ≈23.00s). Also **BLUE STAR HOTEL**, **MƯỜNG THANH NHA TRANG HOTEL**, and **BAC** signs visible in this native frame. | Citadines **(675, 183, 775, 213)**; Blue Star **(430, 640, 495, 656)**; Mường Thanh base **(925, 690, 1115, 712)**; BAC **(506, 279, 532, 297)**. Evidence `pexels-4388349-s012-024-t11.00.png`. |
| `vietnam-saigon-twilight-3450024-12s.mp4` / `pexels-3450024`, **u29** | **SWANCITY** wordmark on foreground right boat, confirmed **0.00s**. Small other boat livery/text also present. | Right boat cabin **(1115, 589, 1203, 608)**. Evidence `vietnam-saigon-twilight-3450024-12s-t00.00.png`. Twilight/contact-sheet scale hid it; native frame makes it readable. |

**Additional unresolved source-label risk:** `construction-workers-9991145-12s.mp4` / `pexels-9991145`, **u10/u18**, has a dark-on-white elongated sticker on the lower lift boom at **4.00s**, approximately **(215, 655, 252, 720)**. It looks like equipment labeling but the brand/text is not reliably readable, even in enlarged detail; do not invent its identity or certify it clean. Evidence `construction-workers-9991145-12s-t04.00.png` and `...-detail.png`. The same equipment appears in the first half of the disjoint construction edit, but an identical readable mark in that segment was not established. Workers' clothes in inspected samples have no recognizable logo.

## New still crops

- **`vinfast-vfe34-logo-free-detail.jpg`, 530 × 400:** opened actual image. Headlight/paintwork only; **no visible badge, wordmark or watermark found in this crop**. SHA-256 `48ec6b3a3de213dd46b7b37c83cf64fc8fd425b4e0c4207c8d875b768b558a14`.
- **`vinfast-vf8-logo-free-detail.jpg`, 390 × 250:** opened actual image. Side doors/handles/bodywork; hub/vehicle badges excluded; **no visible badge, wordmark or watermark found in this crop**. SHA-256 `808b6e64e56b5bcaae6282f7f367492a1397f24c751363a4a11ab680dd2db3fe`.
- **`vingroup-times-city-logo-free-architecture.jpg`, 1440 × 734:** opened after latest update. The lower entrance/base signage region from `vingroup-times-city-fit.jpg` has been removed. **No visible logo/wordmark/watermark found in the new upper-architecture crop.** The original 1440 × 1080 photo has small signage at roughly **x680–915, y755–825**; identity not reliably read here. Do not fall back to that original under the new no-logo rule. The crop is cleared only as an inspected still, not every future reframe/overlay.

Supplementary warning, **not one of the 14 selected moving clips**: `vinfast-factory-vines-fit.jpg` is a VinES entrance plaque photo, not a factory-uniform shot. It visibly contains a large **VinES logo/wordmark** in its center and **SHOT ON VSMART ARIS / NewOne - giaythucpham.vn** watermark at bottom-left. **Not usable unchanged for no-logo output if referenced elsewhere.** It was not in the selected-photo list in the manifest read here, so this is not a claim that it is currently on the timeline.

## Coverage and latest parent update

Inspected **all 14 usable selected moving contact sheets**, excluding both USD selections (`pexels-7735858`, `pexels-7735858-s012-024`) and duplicate factory alternative `pexels-6450803`. Manifest snapshot SHA-256: `a13e0dfabfc07b86a49522555eaf8ca7f0e3e0187f66a7d853309ceccb13f2f9`. The 14 sheets contain **177 timestamped samples**: 1-Hz plus last-frame samples, with one extra boundary sample on the disjoint edit. Opened all sheets; additionally extracted/read **12 native-resolution stills** at targeted times and three enlarged detail crops.

| Contact sheet / derivative base | Samples inspected | Finding |
|---|---|---|
| construction-workers-9991145-12s | 0–11 at 1s +11.967 | Lift sticker unresolved; no recognizable clothing mark. |
| construction-cranes-14059249-12s | 0–11 +11.967 | Confirmed fence logos. |
| office-report-8731467-12s | 0–11 +11.967 | No visible recognizable logo/watermark in samples. |
| customer-handover-5240899-12s | 0–11 +11.967 | No recognizable brand confirmed; inspected terminal face/side at native 0/2/6s, clothes/bag plain in samples. **Removed from u14/u19 by latest parent update; not an active patch item.** Receipt text/terminal markings too small to warrant an all-frame clearance. |
| document-closeup-7646681-12s | 0–8 +8.400 | No recognizable logo/watermark in samples; paper text not fully legible. |
| apartments-sunset-13761469-12s | 0–11 +11.433 | No recognizable logo/watermark in samples. |
| auto-factory-wide-4468754-12s | 0–9 +9.067 | Confirmed YASKAWA tool marks. |
| residential-city-aerial-14335821-12s | 0–11 +11.967 | No recognizable logo/watermark in samples. |
| pexels-8731467-s012-024 | 0–11 +11.967; sheet labels raw 12–23.967 | No recognizable clothing/report logo; watch-face detail not resolved as a brand. |
| pexels-14059249-s012-024 | 0–11 +11.967; labels raw 12–23.967 | Confirmed fence logos. |
| vietnam-coastal-city-4388349-12s | 0–11 +11.967 | Confirmed rooftop wordmark. |
| vietnam-saigon-twilight-3450024-12s | 0–10 +10.667 | Confirmed boat wordmark. |
| pexels-4388349-s012-024 | 0–11 +11.967; labels raw 12–23.967 | Confirmed hotel wordmarks. |
| construction-process-disjoint-12s | 0–5, 5.967, 6–11, 11.967 | Confirmed second-segment fence logos; first-segment equipment needs care. |

Latest parent says retail is removed, all banknotes excluded, Times City uses new crop, and placed moving duration is **147.7s / 33.55%**. Those duration/coverage numbers are **parent-reported, not independently measured by this source-logo check**. The current Python placement table was read only to localize the active findings to units; no final MP4 has been checked here.

**Sampling limit:** no continuous playback, every-frame logo scan, audio review, full-film logo certification or confirmation of all renderer-inserted logo removal. No added stock watermark was recognized in the inspected moving samples; the report flags intrinsic source branding separately. Source positions can move between samples and final crops/scale can change visibility. Patch the confirmed baked-in marks or substitute the affected intervals, then inspect the patched outputs. Existing contact-sheet black timestamp bars are QA labels, not video watermarks.
