# Samsung r06 — dựng lại toàn phim để ổn định chuyển động

Master: Samsung-r06-16x9.mp4, 1920×1080/30fps, 7103khung/236,767giây. SHA256 `13bdf7908d960dd82705606da6fc16300b5fc8aec81615bde6e18881a9a36826`. Giữ nguyên r05 và các bản cũ.

## Đã sửa và lý do

Bỏ hoàn toàn camera1.08 đổi theo part của cảnh mô phỏng; không tự phóng vào rồi trở về sau vài giây. Năm trang báo cáo hiển thị nguyên trang tại cùng một tọa độ/cỡ cố định x392/y141/w1456/h819, đóng ô đúng số, giữ tên/kỳ/đơn vị/trang; không zoom hình sin hay resize nguyên pixel theo mỗi frame. Chuyển động đến từ hành động giải thích, không rung/co giãn cả sân khấu.

Giữ trạng thái dữ liệu ở bottleneck/stack, giữ đầy thanh kết quả sang payoff, giữ cửa sổ thành phố sáng qua các câu cuối; tay giao nhận nội suy tiếp cận/thu tay thay vì đổi vị trí tức thì. Máy đã lắp không nhảy300px lên trước cảnh sau. Nhánh Remotion mới `cinematic/src/samsung-stable`, dựng lại toàn phim một lượt; không warp/nội suy MP4 cũ hoặc fade chồng số/chữ.

Lời/giọng/tốc độ, nội dung và thời điểm100phụ đề,20window footage1422khung=47,4giây/20,0197%, nguồn báo cáo và bộ tư thế Cú giữ nguyên. Vẫn chỉ16:9. Ảnh nguồn/biến thể xử lý wordmark được giữ theo manifest r05. Không có nguồn/media hay số tài chính mới.

## Kiểm kỹ thuật trên MP4 hiện tại

- Full decode cả video/audio đạt; đúng7103khung1080p30. Timestamps tăng đều1/30giây qua7103khung, không trùng timestamp (frame-cadence.json).
- AAC hash giống hệt r05; không TTS/time-stretch hay mix lại. Đo trên MP4: -16.1LUFS, -4.8dBTP.
- Vùng pixel nội bộ của tư thế Cú kiểm7103khung, không vượt ngưỡng; đây không phải kiểm ngữ nghĩa/thẩm mỹ tất cả khung.
- Feature registration tại8 điểm zoom cũ lộ hình: scale của bản mới quanh1.0; bản cũ thường nhảy khoảng1.08. Có danh sách loại trừ điểm bị footage che trong camera-registration.json. Kiểm này xác nhận lỗi đổi cỡ tại các điểm đó, không tự chứng minh cảm nhận mượt toàn phim.
- Hash5ảnh nguồn hiển thị và các footage dùng lại khớp; caption text/timing và footage windows đối chiếu baseline. Report page bounds cố định, không cắt trang.

## Phạm vi xem và giới hạn

Main xem hai sheet native31mẫu, ba sheet moving-proof44mẫu đầu/giữa/cuối và sheet15mẫu tay/nhà máy trước bản dài. Sau xuất, main xem đủ5sheet final-shots (86nhịp) và7sheet final-cuts (85ranh giới×3mẫu trước/tại/sau). Không thấy zoom parity trở lại, trang cắt hẹp, bóng số hoặc khung trống trong các mẫu đó. Các handoff được critic recheck riêng. Có433khung final được lưu; không gọi toàn bộ433khung là main đã xem riêng. Review độc lập ghi cụ thể khung đã xem ở review/MOTION-REVIEW.md, gồm recheck encoded master. Những sheet được tạo không mặc nhiên được tính đã xem.

Ba đoạn thử0–14,1s/77–94,633s/208,6–236,767s có giọng–nhạc–SFX gốc. Không tuyên bố đã nghe/xem liên tục toàn phim; sample/registration/waveform không thay trải nghiệm liên tục. Foley giữ clock cũ ở điểm chạm; xung máy f4592/f4603 đi với Impact ở máy giữ vị trí. Không kiểm lại độc lập số liệu tài chính vì chỉ sửa hình.

Không còn lỗi P0/P1 trong phạm vi review độc lập đã ghi không có nghĩa người dùng duyệt chất lượng. Bản giao để người dùng xem chuyển động. Chưa publish/commit/push.
