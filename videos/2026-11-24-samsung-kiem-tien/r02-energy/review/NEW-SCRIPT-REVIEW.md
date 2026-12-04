# Samsung r02 — new script review

**Pre-TTS recheck, 24 November 2026, 19:27 +07:** re-read the current full source after pose fixes (SHA256 `B5B398F653BB7EABE231DD9E730FF7F92599054E598DE5CC2B425C53094B23D7`). The prose passages flagged below remain unchanged; this review is complete, not queued. Apply the measure/source-attribution and conditional-causation corrections before generating new narration; the repetition trims remain recommended. After changing a sentence, update any associated shot-trigger phrase that was removed or replaced: `samsung_energy.py` asserts an exact normalized phrase match. Source/renderer changes were not made by this critic.

**Verdict: substantially corrected; make the targeted edits below. No further wholesale rewrite needed.** Read all 16 units of `workflows/reference-video/samsung_energy_content.py`, including shot instructions, against the r01 diagnosis. The accounting lesson, storage glossary, repeated opening-source comparison and consolidation detour are gone. The progression now makes sense: familiar device → semiconductor earnings → AI demand → scarce deliverable supply → price/profit leverage → supply constraints → possible reversal → dated update → callback.

This is a script/source review, not approval of pace, acting, effects or sound in an unseen render. Pose/name validation is outside scope. Duration must come from natural local-voice takes; roughly 5–6 minutes is a ceiling, not a target to pad towards.

## Facts checked against cached primary documents

Re-read the relevant PDF text, not just the old summary:

- `research/2026_1Q_conference_eng.pdf`: PDF p5, consolidated operating profit 57.2T; p6, DS operating profit 53.7T, memory-led record earnings, high-value AI sales and higher average selling prices amid supply shortages; p7, AI demand, limited availability and industry price increases; p10, combined MX/NW operating profit 2.8T.
- `research/2025_4Q_conference_eng.pdf`: PDF p5, full-year 2025 operating profit 43.6T.
- `research/2026_3Q_conference_eng.pdf`: PDF p5, Q3 operating profit 107.4T.
- Existing `qa/source-values.json` separately records the reviewed/audited underlying values. The rounded numbers and the historical quarter-versus-year comparison are consistent. This is not a year-on-year growth comparison.

The 100/80/20 → 120/80/40 illustration is mathematically correct, with the same lot and unchanged costs stated. Keep its illustrative label. The script correctly avoids assigning all semiconductor profit to HBM. No new internet research was needed for these unchanged assertions.

## Changes needed before locking narration

1. **e04/e05: retain the actual measure; fix the cash image.** Change “mảng bán dẫn lãi…” to “mảng bán dẫn lãi hoạt động…” and e05's “gộp lại lãi…” to “gộp lại lãi hoạt động…”. This costs almost no time and prevents a shift from the opening's measure. e04 shot “Cửa xưởng kéo dòng tiền…” should instead show the semiconductor contribution to the operating-profit comparison. Operating profit does not establish collected cash. Keep total and DS values on the same scale; their comparison does not decompose every other segment or consolidation adjustment.

2. **e01: restore compact spoken attribution for the two opening numbers.** The shot list requests source pages, but the narration never names those sources/pages. Integrate “Theo hai báo cáo kết quả, cùng ở trang năm…” into the opening comparison, identifying Q1/2026 and full-year 2025 as already written. Keep separate source labels/boxes on the actual pages. This is evidence, not a reason to restore the old accounting lecture.

3. **e06/e07: finish the mechanism instead of narrating the drawing.** e06 can start “Samsung nêu nhu cầu AI là một động lực.” In e07 replace “Trên hình, đường dữ liệu mở rộng, bộ xử lý bớt phải chờ” with “Dữ liệu đến kịp, bộ xử lý bớt phải chờ.” Keep HBM's stacking explanation to its existing single sentence and the final HBM-profit limitation. The four paths are an illustration of throughput, not a literal HBM interface specification. Show the same task stalled, then completed; do not restart a stream of dots indefinitely. This is now useful explanation, provided it resolves into work done.

4. **e12: remove an unsupported company-specific causal jump.** “Chính quãng trễ ấy khiến cung khó đuổi kịp nhu cầu đang tăng nhanh” makes the preceding customer-acceptance vignette sound like Samsung's established reason for the shortage. The checked source establishes shortage, not that particular causal allocation. Replace the final two sentences with: “Có công nghệ chưa có nghĩa giao được hàng ngay; sản phẩm còn phải phù hợp với khách.” Keep this a labeled general mechanism. The acceptance action adds a distinct point, but it does not need another summary of the whole production chain.

5. **e13: make the reversal conditional from its first words.** Replace “Nhưng hàng khan không kéo dài mãi. Xưởng khác làm thêm được hàng, hoặc khách mua chậm lại, cán cân sẽ đổi” with “Nếu nguồn cung tăng hoặc khách mua chậm lại, cán cân có thể đổi.” Begin the next line “Trong tình huống minh họa, cũng bốn người mua lúc nãy…”. The three withdrawn orders must not look like reported Samsung cancellations. Keep the conditional price/profit consequence and the final one-quarter limitation.

## Remaining repetition to trim

- **e08:** replace the three spoken deliveries with “Ba khay giao hết, người thứ tư vẫn chờ.” Let the three distinct handovers carry the sequence; do not say the waiting sentence twice.
- **e10:** delete “Giá bán, chi phí và thứ được bán phải cùng đi vào phép tính.” The preceding actions already establish this. Retain the cost counterexample and product-mix point.
- **e14:** shorten to “Câu chuyện đã đi tiếp: riêng quý ba năm hai nghìn không trăm hai mươi sáu, Samsung công bố lãi hoạt động một trăm lẻ bảy phẩy bốn nghìn tỷ won, ở trang năm tài liệu kết quả quý ba.” The result remains explicitly quarterly; e13 already supplies the warning against extrapolation. Avoid another levers recap here.
- **e16:** delete the opening “Bạn từng nghĩ…” question, which repeats the hook immediately after e15 answers it. Retain a short comment invitation, one subscription invitation, the required disclaimer and fixed farewell. Preserve the required e02 introduction; use its existing action shots to keep the story moving beneath it.

**Observable acceptance for the next visual review:** e08 ends with an unserved customer; e09's unchanged lot/cost leaves a visibly larger remainder; e11/e12 turn a manufactured object into an accepted delivery; e13 reverses the earlier shortage with visibly unsold stock. A first-time viewer can connect those events to earnings without needing the terms DS, DRAM, NAND or SSD. The script now permits that result. Only the rendered sequence can prove it.
