# Samsung r04 — phụ đề tiếng Việt / bớt nhãn lặp lại

24/11/2026, Asia/Saigon. Bản để người dùng xem lại, chưa đăng và chưa được người dùng duyệt hình thức.

## Thay đổi theo yêu cầu trực tiếp

- Bỏ nhãn “hình/ảnh minh họa” lặp lại trên footage và ghi chú mô phỏng ở chân hình. Chỉ bỏ chữ do dự án tự thêm, không xóa watermark của nhà cung cấp.
- Thêm100cue phụ đề tiếng Việt trực tiếp, BeVietnamPro Bold42px, một dòng, nền tối; từx≥350 để tránh Cú Đèn, dải990–1058px. Kèm SRT cùng lời/timing.7056/7103frames có phụ đề; khoảng nghỉ không có chữ.
- Giữ nguồn/trang/đơn vị báo cáo, chuyển lên trên bằng chứng. Riêng ảnh biểu đồ MX/NW thu còn790px chiều cao, giữ tỷ lệ/ô số/trục kỳ1Q25,4Q25,1Q26 để không bị phụ đề che. Giữ nhãn ngắn “VÍ DỤ GIẢ ĐỊNH” ở ví dụ100/80/20→120/80/40.
- Giữ chính xác timeline/r03 footage:1422frames=47,4giây=20,019710% tổng thời lượng; toàn khung45,2giây,ghép2,2giây. Ảnh tĩnh/báo cáo không cộng vào tỷ lệ. Footage mô tả bối cảnh/thao tác chung theo lời; không xác nhận cơ sở, model, hợp đồng hay quy trình HBM của Samsung.

## Kết quả kiểm file thực

- `Samsung-r04-16x9.mp4`:1920×1080/30fps/7103frames/236,766667giây. SHA256 `d6f3b5ac900d3b05e8b0aa37d443d5b894e55ead6bda85baaa8c6afc9796727c`.
- Giải mã toàn bộ cả hình và âm không lỗi. Đo trên MP4:−16,1LUFS,−4,8dBTP.
- Audio AAC giữ nguyên byte stream so với r03: `SHA256=71af8f1b16d841a58023acc30eb5ec663b89f77947006f29f8c1e5c8c986c293`. Không tạo giọng mới, đổi lời hay time-stretch; giọng/nhạc/SFX của r03 giữ nguyên.
- So khớp pixel sáng bên trong tư thế Cú Đèn dự kiến trên7103frames:0frames vượt ngưỡng28; sai số trung bình tối đa14,211. Đây là kiểm vùng pixel được chọn, không thay xem xét toàn hình.
- CaptionJSON có100cue thứ tự không chồng thời gian, không vượt khung; SRT đi kèm giống byte với bản đã canh theo đúng voice/timeline r02. Không tuyên bố kiểm khớp âm vị mới.
- Main đã xem32khung preview trên2contact sheet; sau xuất cuối xem32khung từMP4 trên2contact sheet và ảnh toàn cỡ cue8/frame528. Bản đầu được giữ tại renders/first-caption; ảnh toàn cỡ MX/NW frame1723 đã được xem trong lượt trước. Bao gồm đầu/giữa/cuối, các loại footage, thiếu hàng, phép tính, kiểm/nhận linh kiện, cập nhật báo cáo và inset AI. Các mẫu không thấy nhãn minh họa lặp, phụ đề che Cú Đèn hoặc ô số chính. Bằng chứng hình/frame/cue lưu ởqa/.

## Phạm vi và lưu trữ

Không tuyên bố đã xem/nghe liên tục toàn bộ video, kiểm logo bằng mắt trên từng frame, xác nhận cảm nhận giọng hay được người dùng duyệt. Rà crop/nguồn/logo là kiểm mẫu có ghi nhận. Nguồn pc-build là720p được nâng lên1080p. Pexels là footage minh họa, không chứng minh thông tin tài chính; thông tin tài chính theo hồ sơ nguồn gốc đã lưu của tập. Bản r03/r02/r01 và nguồn gốc giữ nguyên. Không đăng/commit/push.

Source/timing/crop/quyền/hash: footage-windows.json,footage-assets.json,NGUON.md; captionJSON/timeline/script/renderer lưu trongsource-snapshot của batch. Đánh giá độc lập theo phạm vi và phát hiện cụ thể tại review/CAPTION-REVIEW.md; technical pass không phải người dùng duyệt.


## Chốt bản cuối sau sửa khoảng trống dấu tiếng Việt

Reviewer độc lập đã đóng các vấn đề bố cục và P2 khoảng trống cue8 trên preview + số đo cả100cue: glyphcao nhất59px, chừa8px, tổng67≤68px. Parent đã xem cue8/frame5281920×1080 từ MP4 cuối và2sheet32khung mới: dấu “Ẩn Giấu”, thân/chân chữ nằm trong hộp; Cú Đèn không bị che. Đo/giải mã/so hash AAC đã chạy lại trên đúng SHA256 cuối ghi trên; pass. Không còn lỗi bố cục cần sửa được phát hiện trong phạm vi xem mẫu. Review độc lập ghi rõ SHA của bản đầu và giao kiểm bản cuối cho parent; không gán việc kiểm bản cuối của parent thành independent review.
