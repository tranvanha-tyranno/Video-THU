# r09 — narration ASR audit, n01–n19

24/11/2026. **Đủ19 take và19 ASR; mọi số tiền được yêu cầu đều khớp sau mở rộng số. Hai số trang có ASR đáng nghi: n13 “112” thay cho trang12, n16 “113” thay cho trang13.** Có thêm những từ chuyên môn/tên riêng bị nhận dạng khác, ghi dưới đây để kiểm đúng đoạn. Không kết luận ASR khác nghĩa là audio chắc chắn đọc sai; không tự sửa hoặc tái tạo audio/text.

**Đây là kiểm văn bản ASR/receipt/WAV metadata, không nghe trực tiếp.** Không đánh giá độ giống giọng, nhấn/ngắt, chất lượng nghe hoặc synchronization. Không dùng raw token ratio thấp do chữ số làm kết luận lỗi. Timestamps dưới đây là giây local trong từng take theo ASR, không phải căn phoneme đã xác minh.

## Frozen content và độ đủ

- Module `workflows/reference-video/vingroup_documentary_content.py` vẫn có SHA-256 **e36117e371569556649e7acc21892c91663b40980b26b5bd0a581cc82f31e5c3**, đúng bản freeze sau sửa n08. Không thay lời trong lượt audit.
- Đủ `audio/n01…n19.wav`,19 receipt `.json`,19 `-asr.json`. `captionText` của từng receipt khớp nguyên văn scene tương ứng trong module frozen, kể cả n08 “Vật tư đã tới công trường”. Không thiếu hoặc đảo ID.
- **Phân biệt caption với input TTS:** pipeline đang thay tên riêng `Vingroup→Vin-grúp`, `VinFast→Vin-phát` trong trường `text` gửi TTS.6 take có tên riêng chịu biến đổi: n01/n02/n06/n10/n11/n12. Ngoài các thay thế đó, cả19 trường `text` đều khớp công thức pipeline; cả19 `requestSHA256` khớp khi tính lại từ text/preset hash/seed prefix của code. Vì vậy đây không phải byte-for-byte frozen text được gửi TTS; đó là frozen caption cộng lớp hướng dẫn phát âm đã thấy trong code. Audit không tự coi lớp này là bằng chứng phát âm đúng.
- SHA-256 thực tế của cả19 WAV khớp cả receipt và `audioSHA256` của ASR tương ứng.19 receipt cùng preset hash, voice `ova6-reference-local`,48000Hz. Đọc header WAV và đối chiếu durationSeconds khớp. Tổng **325,89s =5 phút25,89s** là độ dài các take gốc cộng lại, không phải thời lượng master có khoảng nghỉ/mix.
- Dùng trực tiếp `vingroup_ova6.expanded_asr_words` và `normalize`, SequenceMatcher chỉ để tìm vị trí khác; không chọn take lỗi bằng một ngưỡng ratio chung. Ví dụ helper ghép `75` + `,8`, `13` + `.717`, `53` + `.900` rồi mở rộng thành từ. `lẻ4` đi sau53.900 được giữ, nên53.904 khớp đúng.

## Số tiền, kỳ và phép chia cần kiểm

Các khoảng ghi dưới đây là **ASR khớp chuỗi số mở rộng**, không xác nhận nghe từng âm:

| Take | Số/cụm frozen cần kiểm | Kết quả ASR sau mở rộng / local |
|---|---|---|
| n01 |75,8 tỷ/ngày; năm2025 |Đúng75,8 ở0,62–1,74s;2025 ở5,94–6,80s. ASR có “đầu năm2025” và từ đứng trước là “ngửa” thay “nửa”; chưa mất năm, cần nghe câu kỳ nếu kiểm độ rõ. |
| n03 |13.717 tỷ |Đúng “mười ba nghìn bảy trăm mười bảy”,4,10–5,44s; raw `13 .717` không là lỗi. |
| n03 |181 ngày |Đúng6,56–7,34s. |
| n03 |75,8 tỷ/ngày |Đúng8,36–9,18s. |
| n04 |12.650 tỷ |Đúng5,24–6,38s; raw `12 .650`. |
| n06 |12.085 tỷ |Đúng4,88–6,08s; helper giữ “không trăm” khi mở rộng085. Không đọc thành12.850/12.805 theo ASR. |
| n12 |>23.000 tỷ |Đúng23.000 ở3,30–3,92s và từ “hơn” đứng trước. |
| n13 |70.749 tỷ |Đúng5,34–6,56s. |
| n15 |−93.000 tỷ |Đúng93.000 ở2,58–3,16s; “âm khoảng” có trong câu ASR, không đảo chiều thành tiền vào. |
| n16 |+53.904 tỷ tài chính thuần |Đúng8,06–9,72s: raw `53 .900 lẻ 4` mở rộng thành “năm mươi ba nghìn chín trăm lẻ bốn”. Câu ASR giữ “thuần dương khoảng”. Không gắn cờ sai giá trị vì rawtokenratio. |
| n18 |75,8 tỷ/ngày recap |Đúng9,26–10,08s. |

Các số lợi nhuận4539,802, phải trả65255,311, gross vay/repay, số dư đầu/cuối/FX và giá trị chính xác phí1066,159 **không có trong frozen VO như headline đọc số**, nên không ghi thiếu khi ASR không xuất hiện. Phạm vi audit số là những số thực sự được đọc, không đòi ASR đọc hộ các crop nguồn.

## Nguồn, trang và các câu thực sự đáng kiểm lại

**Hai nghi vấn số trang cần ưu tiên xác nhận bằng nghe đúng cửa sổ, chưa phải kết luận phát âm sai:**

| Take / local | Frozen | ASR thực tế | Ý nghĩa audit |
|---|---|---|---|
| n13,1,22–2,38s; token số1,38–1,80s |“mình mở lại **trang mười hai**, báo cáo…” |“Minh mở lại **112** báo cáo…” |Helper mở112 thành “một trăm mười hai”; không khớp12. Token probability≈0,342. Có thể ASR nuốt từ “trang” vào digit; không dùng mức xác suất này để chứng minh lỗi audio. |
| n16,0,00–1,34s; token số0,28–0,84s |“Sang **trang mười ba** của báo cáo…” |“Sáng **113** của báo cáo…” |Helper mở113 thành “một trăm mười ba”; không khớp13. Probability≈0,886 vẫn không xác nhận audio đọc113. Cần phân biệt “trang mười ba” với “một trăm mười ba” bằng nghe. |

**Các nguồn/trang khác:** n01 giữ “báo cáo hợp nhất đã soát xét”,page10 nhận thành “chàng10”; n03 page10 đúng; n04 thuyết minh32/page80 đúng số, từ “minh” bị nhận “mình”; n06 page12 đúng; n11 page10 nhận thành “chàng10”; n12 thuyết minh34/page81 đúng số dù “trang” thành “chẳng”; n14 page12 đúng số dù “trang” thành “trà”; n15 page12 đúng. Đây không phải các lỗi số trang mới; các sai khác phụ âm được ghi riêng với hai trường hợp112/113.

**Câu tài chính/tên nguồn nhận dạng khác đủ để lưu ý, không suy rộng sang các lỗi giọng ngoài phạm vi:**

- **n13,7,44–9,92s:** frozen “Tổng này **đã trừ tiền lãi thực trả và thuế đã nộp**”; ASR “Tổng này **đã chư tiền lại thức trả và thuê đã nộp**”. Số70.749 khớp, nhưng chính từ chỉ phép trừ/thuế chưa khớp. Cần kiểm khả năng nghe hiểu câu chống trừ lãi lần nữa.
- **n16,14,88–16,24s:** frozen “nếu lấy tổng này **trừ gốc thêm**”; ASR “nếu lấy tổng này **chứa gốc thêm**”. Phần trước “Trả gốc đã nằm trong đó” và câu cuối “mình sẽ tính một lần chi thành hai lần” còn đủ. Không gọi đây là lỗi số53.904.
- **n12, khoảng6–9s:** ASR giữ **“chủ yếu”, “tài trợ không hoàn lại”, “Chủ tịch Hội đồng Quản trị”**; VinFast bị nhận “viện phát” ở8,64–9,06s. Không có nhận dạng đảo “không hoàn lại” thành “hoàn lại”. Vingroup bị nhận dạng thành các cụm “viện đăng dúc”/“vị đầng giúp”/“vị đông dúp”/“viện đơn giúp”/“Vịnh Đầng giúp” ở n01/n02/n06/n10/n11. Pipeline có alias phát âm như nêu trên; ASR không chứng minh các tên được nghe rõ.
- **n01/n03/n18:** cụm chính “lãi vay” nhận “lại vầy”; n04 “lãi vai”, n06 “lãi vầy”. Phần **“phí phát hành”** được giữ ở n01/n03/n04/n06/n18. Do đây là tên chỉ tiêu trung tâm, đáng kiểm âm câu mở; không tự thay text/alias hoặc yêu cầu tái tạo cả bài chỉ từ các lỗi dấu/phụ âm của ASR.

## Câu cuối từng take / độ đủ

ASR có phần cuối của cả19 take; không thấy một câu cuối bị bỏ hẳn. Trong bảng, “khớp” bỏ qua hoa/thường/dấu câu; các sai khác thật được ghi, không tự sửa transcript:

| Take | Phần cuối cần kiểm / quan sát | ASR cuối / WAV kết thúc (s) |
|---|---|---:|
| n01 |“…đến lúc giao chìa khóa” → ASR “giao **chiều khóa**”; đủ cấu trúc cuối, danh từ cần kiểm độ rõ. |15,88 /16,24 |
| n02 |“…hiểu nhầm nhất: chi phí” → “hiểu **nhấm** nhất, **chỉ phí**”; không mất câu. |16,98 /17,27 |
| n03 |“…hay khoản nào đến hạn trước” khớp. |15,78 /16,19 |
| n04 |“…hai khoản khác nhau so như cùng một thứ” khớp. |16,12 /16,41 |
| n05 |“…khoản lãi phải trả được thanh toán” → “khoản **lái** phải trả được thanh toán”. |15,90 /16,26 |
| n06 |“…dòng tổng chi phí còn gồm cả phí phát hành” khớp. |17,04 /17,43 |
| n07 |“Tiền ứng trước đi cùng một lời hẹn chưa thực hiện” khớp. |15,44 /15,79 |
| n08 |“tiền còn, việc phải làm và tiền phải trả cũng còn” khớp; mở đầu bản freeze cũng đủ. |17,02 /17,31 |
| n09 |“…thiếu tiền để thanh toán ngay” khớp. |16,26 /16,61 |
| n10 |“…chưa kết luận gì về Vingroup” → “**chờ** kết luận gì về **viện đơn giúp**”. Đây là nghi vấn ở **từ phủ định/giới hạn**, cần ưu tiên nghe khoảng16,92–18,30s; không khẳng định câu caveat đã đạt. |18,30 /18,64 |
| n11 |“…những phần rất khác nhau bên trong kết quả ấy” khớp. |16,90 /17,25 |
| n12 |“…hay đã dùng để trả khoản nào” khớp. |16,44 /16,80 |
| n13 |“…không thể coi cả tổng này là tiền lời bán hàng” khớp. |18,60 /18,88 |
| n14 |“…đi cùng nghĩa vụ thanh toán về sau” khớp. |16,58 /16,99 |
| n15 |“…đồng thời trả các khoản vốn đã vay” → “…đồng thời **chả các quản** vốn đã **vai**”. Đủ chiều trả vốn trong ngữ cảnh nhưng có khác nhận dạng. |15,64 /16,05 |
| n16 |“…tính một lần chi thành hai lần” khớp. |18,20 /18,57 |
| n17 |“…phải xem điều kiện và lịch trả” → “…lịch **trà**”. |18,88 /19,18 |
| n18 |“…ngày phải trả, như căn hộ ấy” → “…**ngay** phải trả như **càng** hộ ấy”. |17,56 /17,89 |
| n19 |“Đèn mình vẫn để sáng ở đây. Hẹn bạn ở sự thật tiếp theo.” có đủ; câu cuối khớp. |15,64 /16,13 |

ASR cuối nằm trước cuối WAV **0,28–0,49s** ở cả19 take. Đây là chênh lệch timestamp, **không phải phép đo khoảng lặng thật**, không đủ chứng minh âm cuối không bị cắt. Tuy nhiên không có nhận dạng dừng giữa câu hoặc mất toàn câu kết để gắn cờ thiếu take.

## Kết luận hành động trong phạm vi audit

Không có sai giá trị tiền được ASR chứng minh sau mở rộng số; không có receipt/caption/hash mismatch hoặc thiếu file. **Ưu tiên kiểm trực tiếp n13 trang12, n16 trang13; n10 từ “chưa” ở câu cuối; sau đó n13 “đã trừ…thuế” và n16 “trừ gốc”.** Các tên riêng và “lãi vay” còn bất định do ASR nhận khác. Những nghi vấn này là danh sách cửa sổ kiểm, không phải chỉ thị tự tạo take mới hoặc tự sửa bản freeze.

Không thay audio, ASR JSON, content module, alias phát âm hoặc receipt trong lượt này; chỉ ghi `review/narration-audit.md`. Bản audit không xác lập người dùng duyệt giọng/phim.


## Phụ lục v2 — chỉ n13/n16 sau sửa “trang số”

24/11/2026. Kiểm hai WAV/receipt/ASR hiện tại bằng `expanded_asr_words`, không nghe trực tiếp. Phần audit v1 phía trên được giữ nguyên làm lịch sử; hai nghi vấn112/113 ở đó đã có bằng chứng ASR mới như sau. Nội dung n13/n16 khớp freeze v2 `66b67ab9a1b91a2d2b978b59db25f562294a388ab2c1ffd1ae2549761ad66ed8`; freeze v3 `63aa306bd3e59e14e16361e2ee6d17bde78cb4694973dd8abb249c65eaf73086` chỉ đổi n02 nên không đổi hai lời này.

| Take v2 | Nhận dạng trang / số tiền | Câu cuối, metadata và kết luận |
|---|---|---|
| n13 | ASR **“trang số12”**, sau mở rộng khớp `trang số mười hai` tại1,28–1,96s.70.749 khớp5,44–7,04s. | WAV18,97s; ASR hết18,58s. Cuối `không thể coi cả tổng này là tiền lời bán hàng` đủ. Không còn token112; đóng nghi vấn số trang trong ASR. |
| n16 | ASR **“Sàng tràng số13”**; `số mười ba` khớp0,44–0,90s.53.904 khớp8,24–9,60s (raw `53 .904`), không phải sai số vì chuyển digit. | WAV18,31s; ASR hết17,90s; cuối `mình sẽ tính một lần chi thành hai lần` đủ. Không còn113; vẫn nhận khác dấu/phụ âm của “Sang trang”, không tự kết luận audio phát âm sai. |

Cả hai receipt `captionText` và `text` khớp nguyên văn n13/n16 hiện hành. WAV hash thực tế khớp receipt và ASR:

- n13 **91d3a75fc78f41b2a25110f0d2bfd3abf128982ff678804e378894f7f08b1a87**.
- n16 **4465f32e13fe6e759eec6b559b6dfe7c79c54530cdbfa0641bed87a483a61f7c**.

n13 v2 đã nhận đúng **“đã trừ”** tại8,28–8,72s; nghi vấn từ trừ cũ ở câu này được giải quyết ở cấp ASR. Vẫn nhận “lãi thực trả/thuế” thành “lại thức trả/thuê”; không đổi số hay chiều tiền. n16 v2 vẫn nhận **“trừ gốc thêm” → “chứa gốc thêm”**, token `chứa`15,56–15,88s, cả cụm15,56–16,18s. Đây là nghi vấn nhận dạng còn lại ở câu chống trừ lặp, không phải lỗi53.904, chưa đủ căn cứ tự sửa text/take. Các timestamps là khoảng ASR, không căn phoneme.

Không mở lại n10 để thay “chưa”: take/lời không sửa và ASR “chờ” chưa chứng minh mất phủ định. Không đánh giá lại hoặc thay đổi n01/các take khác. Sau chỉ dẫn mới về intro n02, audit v1 của n02 không chứng nhận take thay thế tương lai; cần kiểm riêng khi main tạo xong. Không sửa audio/ASR/receipt/timing; chỉ nối phụ lục này, giữ nguyên mọi byte phần audit trước.


## Main integration — n02 user-context take

The new n02 take is21.19s,48kHz native; frozen caption contains exact supplied introduction and investment scope statement. Actual ASR preserves the complete introduction, illustrative-project limitation, no-advice statement and final “mình bắt đầu”. It changes some accents/proper-name spelling (e.g. Vingroup) and is not an ear-based pronunciation/similarity assessment. This appendix does not alter the previous reviewer’s findings. Final source/hash/timing are pinned in source-snapshot/manifest.json.
