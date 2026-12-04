# Giọng mục tiêu — mẫu OVA-6

**Cập nhật sau yêu cầu clone 23/11/2026:** đã tạo [preset VieNeu-TTS và mẫu đọc mới](../../../../../audio/voice-clones/ova6/README.md), ID `ova6-reference-local`, và xác minh nạp lại offline. Các ghi chú “chưa tạo clone” dưới đây mô tả giai đoạn nghiên cứu trước đó; trạng thái hiện tại là **đã tạo, chưa đánh giá độ giống bằng nghe/người dùng**. Mẫu denoised và bản mix gốc đều giữ lại; không có huấn luyện trọng số mới.

Yêu cầu 23/11/2026: học kỹ và mô phỏng **chất giọng mẫu video**, không tự quay về giọng mặc định cũ. Đây là chỉ đạo giọng mới; chưa phải bằng chứng đã có clone đạt yêu cầu.

## Những gì giữ lại để đối chiếu

Nguồn nguyên: `docs/video-references/2026-11-23-ova6-nail/source/reference.mp4`. Mix mono 16 kHz để ASR; mẫu mở/giữa/kết 48 kHz ở `audio-examples/`. Các mẫu này **lẫn nhạc và SFX**, không đặt tên là isolated/clean voice. Bộ câu ngắn và mốc cắt nằm trong `voice-study.json` sau bước tổng hợp.

## Cách diễn đạt lấy từ cấu trúc lời

- Xưng mình/bạn; giải thích như trò chuyện, đặt câu hỏi để kéo người xem vào lập luận.
- Câu kể dài có nơi–thời–người xen câu chốt ngắn: chuỗi “20 người / 20 … / 20 …” rồi “Nghe thì nhỏ / nhưng … hạt giống” ở khoảng 101–108s.
- Câu chuyển ý ngắn mang nhiệm vụ: “Vậy…”, “Nhưng…”, câu hỏi “giá rẻ thì có lỗ không?”; dành điểm nhấn cho từ đổi chiều và kết quả.
- Số liệu chỉ là chất liệu trong câu chuyện; sau con số có lời giải thích ý nghĩa, ví dụ so sánh nhà hàng/cơm bình dân khoảng 188–203s.
- Kết hạ về người lao động và callback mở đầu trước CTA. Không giữ cùng một mức cao trào từ đầu đến cuối.

Đây là hướng diễn đọc suy ra từ transcript và dựng hình. **Chưa xác minh bằng nghe trực tiếp** vùng miền, giới tính giọng, độ khàn/ấm/sáng, cảm xúc hay độ tự nhiên. Không bịa nhận xét âm sắc. Đo F0 trên mix cũng không xác nhận căn tính hay giọng sạch.

## Quy trình tạo giọng về sau

1. Chọn ít nhất ba đoạn lời rõ, khác vai trò: kể chuyện, đọc số và chuyển ý. Giữ cả file mix gốc cùng mốc cắt/hash.
2. Nếu tách nhạc, giữ output mới riêng và nghe so sánh xem có hỏng phụ âm/sắc thái; denoise không đồng nghĩa tách giọng.
3. Tạo preset mới có ID riêng `ova6-reference-local`; không ghi đè `nhat-phong-local`. Lưu mô hình, phiên bản, nguồn mẫu, transcript kiểm tra, thông số và seed. Không tự nhận đã fine-tune mô hình.
4. Sinh một câu mới không chép nội dung mẫu; đối chiếu A/B ở tốc độ tự nhiên, không time-stretch để che sai nhịp. Chỉ dùng một narrator nhất quán cho phim.
5. Kiểm tra phát âm và chữ cuối câu bằng ASR + nghe; chỉ nghe mới đánh giá độ giống/độ tự nhiên. Trạng thái hiện tại: **nghiên cứu và bộ tham chiếu, chưa tạo hoặc duyệt clone**.

Không chạy dịch vụ trả phí hay tự xuất một phim mới trong tác vụ nghiên cứu này.
