# Vingroup r04 — bản dựng tư liệu thật

**ĐÃ BỊ THAY THẾ24/11/2026:** người dùng bác hướng quá thiên về ảnh và yêu cầu phối hợp mô phỏng. r04 dừng ở bản nháp/proof, chưa có master mới được giao hoặc duyệt. Các tên export/final-QA/delivery phía dưới mô tả kế hoạch chạy, không chứng minh các file đó đã tồn tại hay đã đạt kiểm tra. Chỉ số90,81% không còn là mục tiêu. Xem nghiên cứu `docs/video-references/2026-11-24-ova6-motion/` và mã `cinematic/src/vingroup-hybrid/`.

Lý do làm lại: người dùng bác r03 vì như slide, hầu như không có ảnh/video đời thực liên quan. r04 dùng tư liệu thật làm khung chính; giữ nguyên giọng/lời/mix/phụ đề440,2giây, Cú Đèn xuyên suốt và yêu cầu không logo. Tất cả bản cũ được giữ nguyên.

`TREATMENT.md` giải thích hướng dựng; `timeline.json` ghi114shot theo câu và asset; `assets/manifest.json`, `research/photo-sources.json` và `research/footage-sources.json` giữ URL/license/creator/hash, khoảng nguồn và crop. `ASSET-CREDITS.md` là ghi công tư liệu thực sự được gọi. `research/commons-candidates.json` chứa cả ứng viên bị loại, không được đếm thành ảnh đã dùng.

Ảnh đúng Royal City/Times City/Ocean Park3/Central Park/Landmark81/VF8 cung cấp bối cảnh tài sản. Clip thao tác là minh họa, không gán thành giao dịch hay cơ sở Vingroup. Con số vẫn thuộc kỳ6T2025 và được đối chiếu nguồn ở `../r02/research/CLAIMS-R02.md` cùng `../research/`, không biến thành hóa đơn trả lãi hiện tại.

Timeline hiện phân loại nền hình:120,17s video quay thật;279,57s ảnh tư liệu;24,00s tài liệu;16,47s đồ họa riêng. Ảnh+video chiếm90,81%thời lượng nền hình, có chữ/đồ họa ngắn phủ trên một phần khung. Đây không phải đo pixel không bị che và không chứng minh độ hay/khớp nghĩa. Ảnh pan/zoom không được tính là clip thực quay.

## Bằng chứng

- `qa/source-inspection.json`, `qa/source-actions-*.jpg`: mẫu1Hz và khung cuối mọi derivative video đã chọn. `qa/crops-*.jpg`: crop ảnh. Các nhãn hiệu phát hiện trước sửa được giữ trong `qa/identified-source-marks/`; không dùng chúng như proof bản cuối.
- `qa/draft-shots-*`: mẫu theo từng shot trong bản nháp thật. Bản nháp đầu có source trước crop cuối, được giữ như intermediate; master phải bundle lại.
- `qa/export-1920-*`, `qa/export-1080-*`: ảnh từng shot từ chính MP4cuối. `qa/final-verification.json`: full decode/frames, loudness trênMP4 và độ liên tục vùng cú. `qa/FINAL-QA.md`: nhận xét đã thực sự quan sát và giới hạn. `qa/delivery.json`: bản giao và hash sau archive.
- Bài học dùng lại: `workflows/reference-video/cinematic/src/reference-ova6/REAL_WORLD_RELEARN.md`, `OVA_PROJECT_PROMPT.md` và AGENTS.md. Lưu bài học không là training model; r04 chưa được người dùng duyệt.

## Chạy lại

Từ repo: `python -X utf8 workflows/reference-video/vingroup_real.py prepare`; `vingroup_real_qa.py sources` và kiểm ảnh/clip. Từ cinematic: `node scripts/render-vingroup-real.mjs draft main --concurrency 4`; xem chuyển động/khớp lời. Chạy `proof main u01,u19,u29`, `still square u01,u09,u19,u23,u30`, rồi `full main`/`full square`. Chỉ `--reuse-bundle` nếu bundle được tạo sau lần sửa source/media cuối. Không ghi đè bundle mà một render khác còn dùng.

Sau hai picture-full: từrepo chạy `vingroup_real.py mux`, `vingroup_real_qa.py verify`, kiểm hình thực, viếtFINAL-QA, `vingroup_real_qa.py archive`. Studio riêng ở `http://localhost:3115/VingroupReal`. Không tự đăng hay tạo lại giọng khi chỉ sửa hình.
