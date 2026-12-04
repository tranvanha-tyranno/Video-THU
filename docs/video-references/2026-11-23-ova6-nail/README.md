# Mẫu người dùng chọn — OVA-6 nail explainer

Nguồn do người dùng cung cấp ngày 23/11/2026, yêu cầu nghiên cứu toàn bộ và lấy làm hướng bắt buộc cho video về sau, kể cả chất giọng.

## Mở nhanh

- [Bóc tách 19 khối liên tiếp, hình + lời + bài học](BLOCK-BY-BLOCK.md)
- [Style bible lưu ngay trong src](../../../workflows/reference-video/cinematic/src/reference-ova6/STYLE-BIBLE.md)
- [Hướng giọng và trạng thái clone](../../../workflows/reference-video/cinematic/src/reference-ova6/VOICE-DIRECTION.md)
- [Toàn lời nhận dạng có thời gian](transcript.md)
- [Thông số giọng, ngắt và các đoạn đối chiếu](voice-study.json)
- [Bản gốc lưu tại repo](source/reference.mp4) · [Nguồn/hash](source/receipt.json)
- [Ảnh tổng quan](overview.jpg) · 550 ảnh trong `frames/` · 19 bảng hình trong `sheets/`
- 19 MP4 có âm thanh ở `segments/`; stream-copy khoảng 30 giây theo keyframe, không coi là điểm cắt chính xác.

## Phạm vi thực sự đã làm

Đã lưu bản gốc và đối chiếu SHA-256; trích mẫu hình toàn thời lượng 1 Hz và kiểm tra 19 bảng hình; đo thay đổi hình ở 4 Hz bằng OpenCV; nhận dạng toàn bộ mix bằng faster-whisper-small local CPU int8; đo loudness toàn mix bằng ffmpeg; trích ví dụ âm thanh và lưu hướng dẫn tái sử dụng trong src/AGENTS/workflow.

Không có xem/nghe AV liên tục, đánh giá âm sắc bằng tai, xác minh thông tin lịch sử/số liệu, xác minh nguồn/giấy phép từng media trong video mẫu, tách giọng sạch, huấn luyện trọng số hay clone giọng được duyệt. ASR sai rõ ở một số tên riêng và từ “nail”; giữ nguyên bản nhận dạng như bằng chứng thay vì sửa rồi gọi đó là transcript gốc.

Tài sản mẫu và bản cắt chỉ phục vụ nghiên cứu nội bộ. Không nhúng lại vào phim mới chỉ vì đã lưu local. Các MP4/WAV trung gian giữ local theo chính sách lưu trữ hiện có; chưa commit/push.

## Công cụ

Đã đọc kho 18 repo. Chọn **OpenCV** cho phân tích hình/cắt ứng viên, ffmpeg sẵn có cho trích xuất/loudness/cắt giữ nguyên AV; tái sử dụng **faster-whisper** đã có model local cho lời Việt. `sherpa-onnx` chưa có trong môi trường kiểm tra, nên không tự cài một stack ASR khác. Không cần tải YouTube, reframe, tracking, phụ đề hay render phim mới trong tác vụ này; không cài 18 repo chỉ để đủ tên.

Tái chạy theo các phase của `workflows/reference-video/study_ova6.py`. Script dùng nguồn đúng tên người dùng cung cấp, không gọi API trả phí và không thay đổi video gốc.
