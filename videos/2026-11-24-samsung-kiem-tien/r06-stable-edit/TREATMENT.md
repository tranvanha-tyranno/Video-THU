# r06 — dựng lại đồng bộ, khung hình ổn định

User rejected r05 camera pumping/jitter and requests one coherent full edit. Keep r05 as rejected for motion, with original bytes. Exact narration, AAC mix, duration, captions, 20 footage windows, owl pose clock and source numbers remain locked.

DECISION: remove the parity-based 1.08 camera jump across all simulation subshots. It was an instantaneous change every ~4 seconds, unrelated to the action. Keep the camera at identity and let the characters/objects move.

DECISION: remove the automatic 90→100→90 report zoom. All five whole pages use the same stable bounds x392/y141/w1456/h819, no integer-rounded resize or reversal. Latest stability request replaces compulsory zoom on every image. No narrow source crop; page context/number boxes/units/source and no-logo display derivatives retained.

DECISION: rebuild the entire film natively from an isolated Remotion composition, including footage, caption and owl layers; do not stabilize the already encoded output with global warping. Avoid blend transitions over text/numbers. Meaningful scene changes remain clean cuts, same-action clauses share their clock/settled state.

Fix cards: global 1.08 parity cuts → identity; five report oscillations → fixed complete pages; e06 repeated bottleneck clause → continuous local action time; e04/e15 result bar → keep completed result instead of empty/reset; e16 repeated host clauses → accumulated window-light clock. Preserve existing contact times/SFX wherever action is unchanged. Audit other state seams before final rendering.

Verification: native first/middle/end moving proofs with original audio, dense strips at previous parity boundaries and state seams, final full decode/CFR timestamps, exact AAC hash, report bounds, owl per-frame check, loudness on final MP4, independent bounded critic. Samples/metrics do not establish continuous watching/listening or user acceptance. Only horizontal 1920×1080p30; no publishing/commit/push.
