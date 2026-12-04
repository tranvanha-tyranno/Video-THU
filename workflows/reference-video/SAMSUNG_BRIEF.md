# Samsung kiếm tiền thế nào — brief và các yêu cầu đã trao đổi

Ngày cập nhật: 24/11/2026, Asia/Saigon.

**Trạng thái mới nhất 24/11/2026:** người dùng yêu cầu khoảng20% footage đời thực đúng lời, sau đó yêu cầu bỏ bớt chữ “ảnh minh họa” và thêm phụ đề tiếng Việt trực tiếp. Đây là ngoại lệ trực tiếp thay thế yêu cầu SRT-rời/không đốt phụ đề trước đây cho tập Samsung. Bản r03 đã xuất và đo1422frames/47,4giây/20,0197% (45,2giây toàn khung,2,2giây ghép),7103frames/3:56,767; đã xuất và kiểm r04-subtitles từ đúng bản đó, giữ audio/frame clock, bỏ nhãn lặp lại,100cue tiếng Việt42px vàSRTkèm. Giữ tên nguồn/trang/đơn vị và nhãn giả định có ý nghĩa, bố trí tránh phụ đề. Không TTS mới/time-stretch; Cú Đèn liên tục/only16:9/no-logo. Hồ sơ `../../videos/2026-11-24-samsung-kiem-tien/r04-subtitles/`. Giữ các bản cũ; bản cuối tại `C:/Users/tyranno/Documents/output/Samsung-kiem-tien-r04/Samsung-r04-16x9.mp4`, phụ đề tiếng Việt có trong hình và SRT kèm. Giải mã toàn file,7103frame Cú Đèn,−16,1LUFS/−4,8dBTP và hash AAC giữ nguyên đều đạt. Bản giao để xem lại, chưa được người dùng duyệt và chưa đăng.

## 1. Các lựa chọn đã được người dùng chốt

- Chủ đề: Samsung kiếm tiền thế nào, vì sao ba tháng lãi hơn cả một năm.
- Góc kể: giải mã kinh doanh, lấy quý I/2026 so cả năm 2025 làm hook; cập nhật ngắn tới quý III/2026.
- Mốc8–9phút là đề xuất cũ, đã được rút gọn theo phản hồi lời lan man/nhịp chậm. Timeline hiện tại3:56,767. Đầu ra duy nhất là MP4 ngang **16:9, 1920×1080, 30 fps**, kể cả khi dùng trên Facebook. Không dựng hoặc xuất bản vuông 1:1, bản dọc 9:16, hoặc đặt video ngang trong khung vuông. Người dùng nhắc lại trực tiếp ngày 24/11/2026.
- Cấm mọi logo, wordmark, watermark kể cả tư liệu, báo cáo và thumbnail. Tên Samsung bằng chữ nội dung thông thường được dùng.
- Giữ hướng OVA-6: thế giới thu nhỏ 2D viền đậm, màu phẳng navy–kem–vàng, giọng ấm mình–bạn; Baloo2 và BeVietnamPro, thumbnail Montserrat Black.
- Có Cú Đèn liên tục, nhiều tư thế theo luồng; nhiều nhân vật mô phỏng hoạt động và tương tác; kết hợp footage thật đang diễn ra hành động, ảnh thật đúng chủ thể, mô phỏng và tài liệu chứng minh.
- Diễn hoạt phải tự nhiên/chân thật về hành vi, tiếp xúc, trọng lượng và hệ quả; chuyển cảnh đẹp, mượt, có lý do trong câu chuyện. Không dùng slide, ảnh zoom hoặc đổi pose đơn thuần để thay diễn biến.
- Thiết kế SFX phong phú xuyên tập, bám hành động và lời; các đoạn thử phải đủ giọng–nhạc–SFX. Không áp số lượng mẫu/cue cứng.
- Theo yêu cầu trực tiếp mới nhất: có phụ đề tiếng Việt trực tiếp trong hình, SRT rời kèm theo; bớt nhãn “ảnh/hình minh họa” lặp lại. Các chữ giải thích khác vẫn ngắn, không nhân đôi ý vô ích.

## 2. Tài sản sẵn có và giới hạn

- Bộ 18 PNG tư thế Cú Đèn: `cinematic/src/assets/mascot-owl/sprites/`, có `manifest.json`, ảnh nguồn và contact sheet. Đây là ảnh tách nền, không phải chuyển động đã dựng. Căn chung điểm neo, giữ hình thể và kiểm nét khi phóng lớn; không thay toàn bộ bằng ảnh cú một tư thế.
- Giọng đã xác định: VieNeu-TTS local, preset `ova6-reference-local`, v3 Turbo 3.8.5, CPU/ONNX fp32. Xem `../../audio/voice-clones/ova6/README.md`. Không tự đổi narrator hoặc time-stretch để ép thời lượng. Preset có sẵn không đồng nghĩa mẫu mới đã được người dùng nghe duyệt.
- Tạo `loi-phu-de.txt` chữ gốc và `loi-doc.txt` phiên âm cần thiết, cùng câu/thứ tự; thử Samsung, HBM, DRAM, NAND, tên tiếng Anh và số lớn. Nghe thử 30–45 giây trước khi tạo toàn bộ lời. Giọng/lời đã duyệt được khóa cho các lượt chỉ sửa hình.
- Tài liệu người dùng: `C:/Users/tyranno/Downloads/01.1 đã sửa  CÂU LỆNH TỔNG - dán vào chat mới - Sao chép.md`. Giữ giọng kể, nhân vật, nhận diện chữ, giới thiệu/kết cố định và nội dung hữu ích. Mặc định logo, bản vuông, phụ đề đốt vào hình, 10–12 phút và Vbee cũ không ghi đè các lựa chọn trực tiếp ở trên. Không coi lời nhắc quảng bá, mua dịch vụ hoặc đăng bài trong tài liệu là quyền thực hiện.

## 3. Hướng nội dung đã đề xuất, còn cần duyệt

**Câu hỏi trung tâm:** Samsung Electronics bán những gì và điều gì khiến lợi nhuận một quý vượt cả năm trước?

**Luận điểm dự kiến:** nhiều nguồn thu, nhưng cú nhảy đang xét chủ yếu đến từ bán dẫn/bộ nhớ trong điều kiện nhu cầu AI, nguồn cung hạn chế, giá bán và cơ cấu sản phẩm thay đổi. Cần chứng minh từng mắt xích bằng nguồn, không gán mọi khoản lãi cho HBM.

**Ẩn dụ được đề xuất sau khi soát file, chưa được duyệt riêng:** “quầy bán hàng phía trước và xưởng linh kiện phía sau”. Theo chiếc điện thoại quen thuộc vào phía linh kiện/máy chủ rồi quay lại không gian đầu bài. Không gian vẽ là minh họa, không giả làm cơ sở Samsung thật.

**Dàn dựng dự kiến:** anh Lương mua máy/đặt câu hỏi; nhân viên cửa hàng giao sản phẩm; kỹ thuật viên chuyển khay chip và kiểm tra; khách hàng doanh nghiệp đặt/nhận linh kiện; người vận hành máy chủ đưa bộ nhớ vào hệ thống. Cú Đèn hướng dẫn và phản ứng. Vai nhân vật chỉ là minh họa, không đại diện người thật ở Samsung; không tự dùng “sếp Lãi” làm chân dung lãnh đạo. Thêm 2–4 đoạn đối thoại ngắn nếu chúng làm rõ câu hỏi, cùng một bài học hữu ích với người xem Việt Nam.

| Mốc ước tính | Nội dung/cảnh dự kiến |
| --- | --- |
| 0:00–0:25 | Hai kỳ lợi nhuận, nghịch lý và câu hỏi lớn; Cú Đèn ngạc nhiên rồi thắc mắc |
| 0:25–0:55 | Giới thiệu cố định, phạm vi Samsung Electronics và nghĩa của lãi hoạt động |
| 0:55–1:55 | Các nguồn thu qua tình huống mua thiết bị và bán linh kiện |
| 1:55–3:15 | Bằng chứng lợi nhuận DS so với tổng công ty và MX/Networks |
| 3:15–4:35 | Bộ xử lý cần bộ nhớ/dữ liệu; thao tác máy chủ thật nối mô phỏng |
| 4:35–5:50 | Một ví dụ giả định giá–chi phí–phần lãi, thay đổi từng bước |
| 5:50–7:10 | Năng lực sản xuất, kiểm tra và giao hàng; vì sao không tăng cung ngay |
| 7:10–8:05 | Điều kiện đảo chiều, giới hạn và cập nhật ngắn quý III/2026 |
| 8:05–8:40 | Trả câu mở bằng ẩn dụ, ba ý chốt, câu hỏi bình luận và lời kết |

Thời gian là ước tính biên tập; thay bằng mốc đo từ lời đọc, giữ tổng 8–9 phút và không ép tốc độ. Mỗi cảnh ghi câu kích hoạt, tác nhân, hành động, trạng thái trước/sau, tài sản/nguồn, tư thế Cú Đèn, chuyển cảnh và cue âm thanh.

Giữ câu giới thiệu: “Mình là Cú Đèn của Sự Thật Ẩn Giấu. Đây là thông tin được chúng tôi tổng hợp từ nhiều nguồn, chỗ nào chưa đúng bạn góp ý ở phần bình luận giúp mình nhé.” Chuyển ngắn “Mình bắt đầu nhé.” rồi vào nội dung. Giới thiệu sau hook, chậm nhất giây 60.

Giữ câu kết: “Đèn mình vẫn để sáng ở đây. Hẹn bạn ở sự thật tiếp theo.” Chỉ mời đăng ký một lần ở cuối. Thêm câu: “Nội dung mang tính chia sẻ góc nhìn, không phải lời khuyên đầu tư.”

## 4. Hồ sơ số liệu cần kiểm lại trước khi khóa lời

Các số dưới đây được ghi lại từ lượt nghiên cứu trực tuyến trước trong cuộc trò chuyện, **không được kiểm lại độc lập ở lượt lưu brief này**. Đối chiếu báo cáo tài chính công bố sau bản trình bày kết quả trước khi tạo giọng; ghi trang, ô số, đơn vị, phiên bản và hash nguồn. Đây chưa phải hồ sơ fact-check hoàn tất.

| Nội dung đã ghi nhận | Nguồn gốc để đối chiếu |
| --- | --- |
| Lãi hoạt động hợp nhất quý I/2026: 57,2 nghìn tỷ won | [Công bố quý I/2026](https://news.samsung.com/global/samsung-electronics-announces-first-quarter-2026-results) |
| Lãi hoạt động hợp nhất cả năm 2025: 43,6 nghìn tỷ won | [Công bố cả năm 2025](https://news.samsung.com/global/samsung-electronics-announces-fourth-quarter-and-fy-2025-results) |
| DS quý I/2026: 53,7; MX và Networks: 2,8 nghìn tỷ won | [Trình bày quý I/2026: DS trang PDF6, MX/NW trang PDF10](https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_1Q_conference_eng.pdf) |
| Lãi hoạt động quý III/2026: 107,4 nghìn tỷ won, chỉ làm cập nhật ngắn | [Công bố quý III/2026](https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results) |

- So cùng chỉ tiêu và phạm vi hợp nhất; không đồng nhất với tiền mặt hoặc lãi sau thuế. Không gộp mọi doanh nghiệp mang tên Samsung.
- Mức quý I cao hơn cả năm khoảng 31% là phép tính từ số làm tròn, không phải tăng trưởng cùng kỳ. 53,7/57,2 xấp xỉ 94% là đối chiếu DS/tổng theo số công bố, không phải lợi nhuận riêng HBM.
- Không cộng doanh thu mảng có giao dịch nội bộ thành doanh thu hợp nhất. Nhận định nguyên nhân từ công ty phải được quy nguồn.
- Ví dụ 100 → 120 doanh thu, chi phí giữ 80, lãi 20 → 40 chỉ là mô hình giả định cùng lượng bán và chi phí không đổi. Phải nêu giả định; không dùng để định lượng kết quả Samsung thật hoặc hứa lợi nhuận.
- Ô số trên trang gốc phải được đóng khung, giữ chỉ tiêu/kỳ/đơn vị đủ đọc, nguồn/trang trên hình và lời. Crop tránh logo mà vẫn giữ đủ ngữ cảnh; báo cáo được lưu nguyên bản ngoài hình xuất.

## 5. Âm thanh và kiểm diễn hoạt

- Chọn âm thanh thu sẵn có nguồn/quyền dùng: môi trường cửa hàng/phòng máy, thao tác sản phẩm, khay chip, đóng gói; âm thanh minh họa dữ liệu, giá và phân bổ; nhấn số và chuyển cảnh. Không gán tiếng máy stock thành âm thanh ghi thực tế tại Samsung.
- Ghi từng cue theo câu thoại và tiếp xúc/chuyển động; kiểm đa dạng, khoảng yên, mức giọng rõ, thời gian đầu/đuôi. Mô phỏng dùng âm thanh gợi ý, không giả là bản thu hoạt động bên trong chip.
- Kiểm giọng > SFX > nhạc, duck nhạc theo lời, đo trên MP4 cuối khoảng −16 LUFS và true peak không quá −4 dBTP. Không coi số đo thay cho nghe thử có hình.
- Đoạn thử phải cho thấy chuẩn bị → thao tác → phản ứng; chuyển động có trọng lượng, điểm neo và tiếp xúc. Kiểm trượt chân, xuyên vật, nhảy vị trí, bóng chồng và méo hình. Không tự đổi phong cách OVA thành 3D/photoreal.

## 6. Các mốc kiểm/duyệt và đầu ra

1. Hoàn thiện B2 còn thiếu: 5 tiêu đề tối đa 70 ký tự, chữ thumbnail hai dòng tương ứng, 3 hook, ẩn dụ và dàn ý để người dùng kiểm. Chủ đề đã có; không quay lại yêu cầu chọn ba chủ đề mới.
2. Viết và soát toàn lời, bảng nguồn, bản đồ lập luận; cụ thể hóa đối thoại và bài học. Duyệt kịch bản trước giọng; duyệt giọng trước khi khóa timeline hình.
3. Lập toàn bộ phân cảnh, ảnh tổng và khung lớn. Chuẩn bị ba đoạn chuyển động đầu/giữa/cuối, tổng khoảng 60–75 giây, đủ giọng–nhạc–SFX. Mẫu lời đầu 30–45 giây có thể dùng lại phần đã duyệt, không bắt tạo lại vô ích.
4. Sau các mốc duyệt của brief, dựng nháp toàn tập; sửa theo phản hồi rồi xuất bản cuối. Giữ bản cũ. Kiểm độc lập nội dung và hình; technical pass không phải người dùng duyệt.
5. Kiểm toàn bộ khoảng tư liệu, logo, đúng chủ thể, nguồn/quyền; kiểm ô số và lời, nhân vật/Cú Đèn, chuyển cảnh/SFX, giải mã toàn MP4 và âm thanh. Ghi phạm vi xem/nghe thực sự, không suy ASR/contact sheet thành playback đầy đủ.
6. Bàn giao MP4 16:9, SRT, lời đọc, nguồn/quyền, source/timeline/cue list và QA; thumbnail mẫu khung vàng nửa trên, 2–4 phương án ghép để chọn; SEO có nguồn/mốc chương/công khai AI. Bản nháp để thư mục làm việc, bản được duyệt mới vào thư mục giao cuối. Không tự đăng, quảng bá lớp, commit hoặc push.

Quy tắc bắt buộc áp dụng toàn dự án: [AGENTS.md](../../AGENTS.md) và [OVA_PROJECT_PROMPT.md](OVA_PROJECT_PROMPT.md). Đọc thêm [kho công cụ](cinematic/src/VIDEO-TOOLKIT-REPOS.md), [nguyên tắc nội dung](CONTENT_FIRST.md) và [phân tích OVA-6](../../docs/video-references/2026-11-24-ova6-motion/TECHNICAL-PLAYBOOK.md) trước bước sản xuất tương ứng.


## Sửa ảnh đầy đủ sau r04 —24/11/2026

Người dùng từ chối crop báo cáo dải hẹp, yêu cầu ảnh đầy đủ rồi zoom mượt và áp dụng tất cả video sau. Sửa toàn bộ5ảnh báo cáo trong r05-full-images từ trang nguồn nguyên vẹn, giữ ngữ cảnh/ô số, phụ đề tiếng Việt/Cú Đèn,47,4giây footage và audio/timeline r04; bảo toàn các bản cũ. Đây là yêu cầu mới thay thế recipe crop nhỏ của r01–r04.

24/11/2026 — Tiếp tục hoàn tất bản sửa r04 trong `r05-full-images/`: master `exports/Samsung-r05-16x9.mp4`, 7103 khung/236,767 giây/1920×1080p30. Năm trang báo cáo đầy đủ zoom 90%→100%→90%, 809 khung; nguyên bản và bản hiển thị xử lý riêng wordmark có manifest/hash. Bản sau sửa wordmark MX/NW có SHA256 `4dd8a287ca3c51a8672274d91199db4b3a756d541646653ece181a6e3766630d`; AAC giống r04, footage 1422 khung giữ nguyên. Receipt full decode, −16,1 LUFS/−4,8 dBTP; phạm vi kiểm hình và giới hạn tại `qa/FINAL-QA.md`. Xuất để người dùng xem lại, không tự coi kỹ thuật đạt là duyệt chất lượng.


## 24/11/2026 — Dựng ổn định, bỏ phóng–thu lặp

Người dùng bác độ mượt Samsung r05 và yêu cầu edit đồng bộ cả video. Không áp zoom vào–ra tự động cho mỗi ảnh/trang, không nhảy cỡ máy theo số thứ tự shot hoặc hết 3–4 giây. Giữ cùng điểm neo/cỡ khung trong một hành động và khi đọc số; chỉ đổi máy có mục đích, nối vận tốc nếu máy chuyển động. Giữ ảnh/trang đầy đủ; ảnh đầy đủ không bắt buộc phải zoom liên tục. Không dùng làm mờ/optical flow hay hòa hai số để che cú nhảy. Giữ trạng thái đã đạt qua các mệnh đề, tay trao nhận cần tiếp xúc và buông liên tục. Kiểm chuỗi khung sát nhau và đoạn chuyển động hoàn chỉnh; khung mẫu/đo scale không thay trải nghiệm xem. Samsung sửa riêng r06-stable-edit, source cinematic/src/samsung-stable; giữ r05 là lịch sử bị bác về motion.


24/11/2026 — SAMSUNG r06 STABLE EDIT: Người dùng bác độ mượt r05, yêu cầu edit đồng bộ ổn định. Bản mới `videos/2026-11-24-samsung-kiem-tien/r06-stable-edit/exports/Samsung-r06-16x9.mp4`,236,767s/7103frames/1920×1080p30, SHA256 `13bdf7908d960dd82705606da6fc16300b5fc8aec81615bde6e18881a9a36826`. Source cô lập `cinematic/src/samsung-stable/`, pipeline `samsung_stable.py`. Bỏ toàn bộ camera1.08theopart và zoom báo cáo sin90→100→90; giữ trang đầy đủ cùng cỡ khi đọc. Nối trạng thái packet/thanhkếtquả/đènthànhphố, sửa tay giao nhận và bỏ máy nhảy lên300px. AACgiốngr05, caption/20windowfootage1422frames giữ nguyên. Full decode/CFRtimestamps, −16,1LUFS/−4,8dBTP, per-frameowl đạt; registration8điểmzoomcũ về1.0. Main xem5sheet86nhịp+7sheet85cut×3mẫu; critic kiểm proof và13windowfinal theo phạm vi ghi riêng. Không nghe/xem liên tục; chưa người dùng duyệt, không publish/commit/push. r05 giữ là bản bị bác về motion.


25/11/2026 — SAMSUNG r06 SELF-REVIEW: Sau câu hỏi người dùng về việc tự xem, rà237mẫu1fps xuyên bản xuất và chuỗi hành động0,2s cho thấy r06 chỉ sửa camera pumping, chưa đạt chất lượng dựng: nhiều hold đồ họa4–6s, packet đứng yên khi nói cấp dữ liệu, cắt rời và tay kéo dài. Xem r06-stable-edit/review/self-review-20261125/SELF-REVIEW.md. Không coi technical/bounded pass là nghiệm thu cả phim; chưa xem/nghe liên tục. Lượt này lưu tự đánh giá, không xuất bản hay tạo master mới.
