# Vingroup r10 — ít chữ, đúng bối cảnh, từng hành động

24/11/2026. Người dùng bác r09 vì ba lỗi: quá nhiều chữ, cảnh thực không khớp Vin, mô phỏng quá nhiều thứ. Đây là bản sửa toàn bộ hình, giữ exact narration/final mix337,533s và mọi bản trước. Không tạo giọng mới, không publish. Chỉ16:9 FullHD30fps, không logo, Cú Đèn từ bộ18biểu cảm liên tục.

Mỗi nhịp có một điểm cần nhìn: nguyên nhân → hành động → hệ quả. Mô phỏng chỉ2–3đối tượng chính tại một thời điểm; cắt sang cận cảnh tiếp theo khi lời đổi ý, giữ tiền/nghĩa vụ/tiến độ đúng. Tối giản không phải xóa hết nhãn khiến hình học vô danh khó hiểu, cũng không phải giữ ảnh tĩnh suốt đoạn. Phải thấy tiền đổi chỗ/số dư đổi, chìa khóa đổi tay, vật tư tới, hóa đơn chưa trả/đã trả hoặc ngày thu vượt hạn cố định.

Bỏ subtitle nguyên câu khỏi hình; xuất riêng SRT tùy chọn. Không giữ đồng thời eyebrow, headline, badge, vai trò, trạng thái, nguồn, metadata, subtitle. Chỉ một kết luận hoặc số đang đọc; nhãn ngắn cần thiết để biết ai/đối tượng gì vẫn được giữ. Báo cáo gốc là ngoại lệ có chữ: khoanh đúng ô, giữ dòng nguồn/kỳ/trang/đơn vị, không thêm đoạn diễn giải quanh scan. Không biến source row thành ô số tự vẽ.

Bỏ toàn bộ stock công trường, ảnh trích và clip bàn giao generic của r09. Dùng6ảnh thực thể theo receipt: Times City, Royal City, Central Park, VF8, Landmark81night. Không suy địa lý từ khuôn mặt hoặc khẳng định những người bị bác là người châu Phi. Ảnh chỉ xác lập thực thể/bối cảnh; không chứng minh giao dịch, nguồn tiền, dự án thiếu tiền hoặc tiến độ kỳ2025. Các việc giả định trong lời phải vẽ thành mô phỏng có nhãn minh họa. TimesCity/CentralRiver được crop thêm để bỏ chữ thương mại ở dải dưới; dusk/ocean-water loại khỏipublic.

Code: cinematic/src/vingroup-clarity-film/{core,objects,mechanisms,editorial,index}.tsx; entry vingroup-clarity-entry.tsx. Renderer render-vingroup-clarity-film.mjs; QA vingroup_clarity_qa.py. Batch r10-clarity, assets/publicisolated. Giữ exact mix vớiSHA d4356ac3688acd2272ea928ced7185fa60f65171560f9f94cb5f1e78d9e7fdad.

Render strictTS rồi movingproof đầu/giữa/cuối, inspect actualframe/crops theo lời; critic kiểm3complaints thay vì chỉ đóng lỗi math/wordmark. Source/hash/wordcount/sceneIDs/decode không phải aesthetic approval. FullHDmaster xongđomỗi frame giải mã, audioAACsoexactmix, loudnessstereo/mono chínhMP4; sourcepicturecolorđượcđọc trướcchuyểnBT709limited90ktimebase. Giữ QA kỹthuật, quan sát thịgiác và phản hồi người dùng riêng. Không nhận đã nghe/xemAVliên tục nếu chỉ lấy mẫu ảnh và đoâm.


Bounded source-scene recheck found two semantic errors after simplification: moving a bare payable into a cash circle; unnamed expense/payment boxes. The final renderer replaces the first with a static existing row “Điều chỉnh tăng phải trả” inside the reported calculation “Dòng tiền kinh doanh thuần”, and labels the second “Chi phí”≠“Đã trả”. Actual repaired n13/n14/n19 MP4 frames were independently checked. Full base render remains as history; `vingroup_clarity_finish.py` normalizes and splices those3intervals thenmuxes exact existing mix. Snapshot-repaired extends source-snapshot; final QA uses actual assembled export.
