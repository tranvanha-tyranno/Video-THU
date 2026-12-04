# Vingroup — bản nâng cấp r02

**Trạng thái mới nhất: BỊ NGƯỜI DÙNG BÁC** vì chuyển cảnh kém, footage không khớp nội dung và mô phỏng khó hiểu. Các nhãn pending/technical-pass bên dưới là lịch sử, không phải chấp nhận thẩm mỹ. Bản sửa nằm ở `../r03/`; giữ nguyên toàn bộ r02.

Phản hồi gốc: thiếu hình thực tế và lời yếu; r01 bị bác, giữ nguyên. Chỉ thị mới nhất: không bất kỳ logo; vẫn giữ Cú Đèn dẫn chuyện theo yêu cầu riêng.

Bản mới dùng một trục hai lịch (tiền về / nghĩa vụ đến hạn), 29 đoạn lời mới, giọng local OVA-6; tổng timeline 440,2 giây, 13.206 khung/30fps. Tỷ lệ footage thật sau rà ý nghĩa là 114,6 giây (26,03%), ảnh thật 24 giây; trang báo cáo và đồ họa được thống kê riêng. Các số là kỳ 6T2025, không phải hóa đơn lãi mỗi ngày hiện tại.

## Nguồn và quy trình

- Prompt dùng lại: `workflows/reference-video/OVA_PROJECT_PROMPT.md`.
- Nghiên cứu ba kênh: `docs/video-references/2026-11-23-three-channels/README.md` và các RESEARCH.md / sources.json. 9 caption đầy đủ, 243 thời điểm hình chọn mẫu; không tự nhận xem/nghe AV liên tục hoặc biết retention.
- `research/CLAIMS-R02.md`, nguồn cũ ở `../research/`, Note34 gốc ở `references/note34-source.png`.
- `review/editorial-independent.md`: full script và bản sửa; accepted ở cấp văn bản, không phải người dùng duyệt hình/giọng.
- `assets/manifest.json`, `ASSET-CREDITS.md`, `assets/logo-free-photo-crops.json`: nguồn/license/hash, khoảng sử dụng và crop. Bản gốc ảnh/video giữ riêng.
- `timeline.json`: shot, cue, phụ đề theo thời gian global. `loi-phu-de.txt` và `loi-doc.txt` giữ khác biệt phiên âm tên riêng.
- `audio/`: exact take, preset hash, seed, ASR; u21 take seed42 giữ trong superseded-u21-seed42 do hai ASR đọc sai số cuối, seed77 mới nhận 52.309. ASR là chẩn đoán, không phải nghe trực tiếp.
- `packaging/`: ba thumbnail hiện hành không logo và SEO; bản có logo cũ chỉ lưu `legacy-logo-preview/`.
- `exports/`: 16x9, 1x1 và SRT sau khi thực sự xuất. Kiểm `qa/export-verification.json` và `qa/FINAL-QA.md` để biết trạng thái hoàn tất thực tế.

## Chạy lại

Từ repo: `python -X utf8 workflows/reference-video/vingroup_upgrade.py prepare`; dùng venv VieNeu và HF_HOME offline đã ghi trong workflow giọng để chạy `speak`; rồi Python global chạy `align`, `timeline`, `mix`. Không ghi đè take khác text/preset/seed.

Từ cinematic: `node scripts/render-vingroup-upgrade.mjs still main`; `proof main u01,u19,u25`; sau kiểm dùng `full main` và `full square`. Không reuse bundle sau thay source/media. Khi chỉ sửa vài cảnh, dùng `patch main u01,u02,u10,u12,u14,u18,u19,u20,u22,u26,u29,u30 --out ABS_PATCH_DIR` (và square), rồi `vingroup_upgrade_qa.py patch`, `mux`, `verify`, `archive`. Patch xác nhận nguyên thời gian/lời/caption/mix, thay toàn khung của đúng cảnh và giữ picture cũ; encode lại không đồng nghĩa pixel byte-identical.

Bản mới chờ phản hồi người dùng; không publish tự động. Không khẳng định đã huấn luyện model, đã nghe toàn bộ giọng hoặc hoàn tất kiểm thẩm mỹ từ việc decode đủ khung.
