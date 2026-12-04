# Final asset handoff

Added exactly 24.0 seconds: two 1280×720, 30fps, 360-frame real-footage derivatives. Existing media was not overwritten. The authoritative manifest preserves all IDs and kinds; excludes both US-dollar selections and duplicate factory 6450803 via usableForFilm=false and selectionStatus=excluded-retained.

| ID | File | Source selection |
|---|---|---|
| pexels-4388349-s012-024 | derivatives/pexels-4388349-s012-024.mp4 | coastal Vietnam city source 12–24s |
| construction-process-disjoint-12s | derivatives/construction-process-disjoint-12s.mp4 | 6s worker/crane shot from source 9991145 after 12s, then 6s unfinished-building shot from 14059249 after 24s; hard cut at 6s |

The construction edit records both source URLs, creators, licenses and raw hashes in sourceSegments. Conservative decoder bounds are 12–18.1s and 24–30.1s; each segment contributes exactly 180 frames. Saigon raw has no further usable duration; coastal raw has insufficient remaining duration for two continuous 12s selections, so the second is transparently a two-shot construction edit.

Usable moving pool: **159.7 seconds** after dollar and duplicate-factory exclusions. This is **35.49% of 450s / 31.94% of 500s**. No photos count toward this total. Parent must actually place at least 150 moving seconds to achieve 30% at 500s.

Both new full selections were inspected via OpenCV 1Hz contact sheets, final-frame samples, and samples around the construction cut. Full decode, hashes and same-raw non-overlap checks passed. No claim of continuous watching or listening. See validation-final.json and source-interval-ledger-final.json. Earlier handoff coverage figures are superseded by this file and manifest.json.

Six selected photo identities/statuses remain as recorded in photo-status.json, including the uploader-attributed Hai Van Bay limitation. No photo was replaced. Failed intermediate construction encodes remain unselected and outside the manifest.
