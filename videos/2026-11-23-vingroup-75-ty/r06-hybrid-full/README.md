# Vingroup — bản dựng kết hợp đầy đủ

Người dùng chấp nhận ba cảnh r05và yêu cầu làm cả phim ngày24/11/2026. Bảnmới giữ440,2giây/13206khung/30fps, nguyên lời/giọngOVA6/mix/phụđề và CúĐèn; hình kết hợp ảnh đúng tài sản, footage thao tác/công trình minh họa, báo cáo gốc và cảnh2Dgiải cơ chế. Không chèn logo; các nhãn hiệu phát hiện được tránh bằng crop/loại asset, không xóa watermark để tái sử dụng.

Đầu ra: `exports/Vingroup-hybrid-16x9.mp4` và `exports/Vingroup-hybrid-1x1.mp4`. Tên file ở đây là đích xuất; chỉ `qa/*-verification.json` và `qa/delivery.json` xác nhận file đã hoàn thành và kiểm. Không gọi nháp hoặc bảntrướcsửa là bảncuối.

[TREATMENT.md](TREATMENT.md) ghi cách dựng29đoạn. [ASSET-CREDITS.md](ASSET-CREDITS.md), `asset-manifest.json`, `render-assets.json` giữ nguồn/license/crop/hash. `timeline.json`, `qa/timing-lock.json` khóa lời/phụđề/time; `source/` giữ mã snapshot. Số liệu và giới hạn thuộc kỳ6T2025, đọc `../r02/research/CLAIMS-R02.md`; không gọi đây là chi phí trả mỗi ngày hiện tại.

## Chạy lại

Từrepo: `python -X utf8 workflows/reference-video/vingroup_hybrid_full.py prepare`.

Từcinematic: `node scripts/render-vingroup-hybrid-full.mjs stills`; `proof --scenes u01,u18,u31 --reuse-bundle`; `full --reuse-bundle`; `full --square --reuse-bundle`. Khi sửa mã phải bundlelại; không ghi đè bundle mà jobđang dùng. Có `--bundle-name repair-bundle` để cô lập vòngsửa. Studio `http://localhost:3117/VingroupHybridFull`.

Main có vòngsửa giới hạn6đoạn sau ràsoát; picturefirstpassđược giữ. Các đoạn sửa dùng `repair --scenes u02,u18,u22,u24,u26,u29 --bundle-name repair-bundle`, sau đó từrepo `vingroup_hybrid_full.py repair-main`. Bảnvuông xuất lại toànkhung vì bổ sung nhãn thiết yếu độc lập và đổi vùng bốtrí; không splice hìnhvuông từ hai layout khác nhau.

Từrepo: `vingroup_hybrid_full.py mux`, `vingroup_hybrid_full_qa.py main` và `... square`. Giữ các phép đo khác phảnbiện/thẩmmỹ/ngườidùngchấpnhận; `qa/FINAL-QA.md` ghi đúng phạm vi quan sát. Không tuyên bố đã nghe liên tục từ waveform/PCM, hoặc lưu bài học là huấnluyệntrọngsố.
