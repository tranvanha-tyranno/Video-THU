# Ba cảnh kiểm chứng sau nghiên cứu OVA6

**Cập nhật24/11/2026:** sau bảnkiểmchứng này, người dùng đã nói “tốt đúng theo yêu cầu của tôi r đó” và yêu cầu dựng cảphim. Hướng ba cảnh được chấp nhận; toànphim mới đã xuất trong `../r06-hybrid-full/`. Những dòng trạngthái chưađượcduyệt phía dưới là lịch sử trước phản hồi, không còn phủ nhận approvalhướng ba cảnh.

24/11/2026. Bản46,367giây,1920×1080/30fps. Đây là ba đoạn không liền kề từ phim Vingroup, dùng để kiểm cách vận hành hình sau phản hồi mới nhất. Chưa xuất lại toàn bộ phim440,2giây; không tự ghi thành người dùng đã duyệt.

Xem `renders/main-hybrid-study.mp4`. Giữ các bản trước sửa nhãn/chồng hình trong cùng thư mục, không giao chúng như bản mới nhất.

## Cơ chế đã dựng

| Đoạn | Trước → hành động → sau | Tư liệu và vai trò |
| --- | --- | --- |
| u09 | Tháng6ghi chi phí, tiền chưa đi → tới kỳ tháng7chuyển tiền → số dư mô hình giảm; sau đó đối chiếu hai dòng báo cáo | Quay thao tác lịch, hai dòng báo cáo gốc; không dùng ví dụ để giải toàn bộ chênh lệch doanh nghiệp |
| u19 | Người mua ứng trước → số dư tăng → công trình vẫn chưa xong, hóa đơn vẫn còn nghĩa vụ | Quay công trường mở cảnh; bàn giao chìa khóa trong mô hình giữ nguyên; cả hai footage là minh họa |
| u25 | Một lịch thu tiền và một hạn nợ → ngày thu lùi, hạn trả đứng → dự phòng/chọn phương án nối khoảng lệch | Công trường quay thật mở cảnh; ảnh Times City trở lại ở câu tài sản lớn, không giả là chứng cứ lịch nợ |

Các quan hệ giữ neo; tiền có người gửi/nhận; giấy phải trả không tự tạo tiền. Chuyển trạng thái chữ tức thời, không crossfade hai câu cùng vị trí. Tư liệu thật mở hoạt động hoặc làm rõ hành động; mô phỏng giải phần quan hệ/thời gian.

## Nguồn và mã

- Bóc mẫu: [báo cáo kỹ thuật](../../../docs/video-references/2026-11-24-ova6-motion/TECHNICAL-PLAYBOOK.md), [80trạng thái](../../../docs/video-references/2026-11-24-ova6-motion/SCENE-BY-SCENE.md), [phạm vi quan sát](../../../docs/video-references/2026-11-24-ova6-motion/review-scope.json).
- Mã dùng lại: `workflows/reference-video/cinematic/src/vingroup-hybrid/` và `vingroup-hybrid-entry.tsx`. Bản chụp nguồn/hash trong `source/`, `source-snapshot.json`.
- `source-inventory.json`, [ghi công](ASSET-CREDITS.md), manifest/license/crop/raw r04. Không dùng hình/nhạc/logo của phim mẫu vào output.
- Mix từr02giữ nguyên; ba khoảng bắt đầu khung3455,7461,10404và dài437,476,478khung. Không tạo hoặc tăng tốc giọng. AACxuất lại khác bytes bảnWAVgốc.

## Chạy lại

Từ cinematic: `node scripts/render-vingroup-hybrid-study.mjs stills`, rồi `full --reuse-bundle`. Khi đổi mã/tư liệu phải bundle lại; không đổi bundle khi một render đang dùng. Preview riêng `http://localhost:3116/VingroupHybridStudy`. Có bố cục vuông để kiểm, chưa giao master vuông từ nghiên cứu này.

Từ repo: `python -X utf8 workflows/reference-video/vingroup_hybrid_study_qa.py main`. `qa/main-verification.json` ghi giải mã toàn bộ, so âm thanh và vùng mascot; các sheet `qa/main-motion-*` lấy từMP4thật. Chi tiết đã thực sự quan sát và các sửa lỗi trong `qa/REVIEW.md`. Số đo/frame/ảnh mẫu không tự xác nhận xem/nghe liên tục hoặc chất lượng được người dùng chấp nhận.
