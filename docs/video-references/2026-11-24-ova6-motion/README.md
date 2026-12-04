# Nghiên cứu lại OVA6 — 24/11/2026

Kết quả: [bóc tách kỹ thuật](TECHNICAL-PLAYBOOK.md), [80 trạng thái toàn phim](SCENE-BY-SCENE.md), [viewer video gốc theo mốc](index.html).

[Mở10cửa sổ chuyển động](dense.html): chọn cửa sổ, mở lớn sheet và nhảy về mốc video; trạng thái đã trích/đã quan sát được ghi riêng trong `review-scope.json`.

Chạy từ thư mục repo:

```powershell
python -m http.server 3120 --bind 127.0.0.1 --directory docs/video-references
```

Mở http://localhost:3120/2026-11-24-ova6-motion/ . Video gốc phục vụ nghiên cứu, không phải output mới. Tài liệu nêu rõ khung đã trích, phạm vi đã quan sát, phép đo tự động và giới hạn; không tuyên bố nghe/xem liên tục toàn bộ AV.

`frame-analysis.json`: toàn bộ16513khung giải mã; `dense-windows.json`:1064khung trong10cửa sổ; `object-fade-measurements.json`:ước lượngalpha theoROI; `scene-catalog.json`:80trạng thái biên tập; `transition-samples.json`:64ứng viên chuyển cảnh tự động, chưa phải cutlist được duyệt.

Mã tái lập: `workflows/reference-video/relearn_ova6_motion.py` và `ova6_scene_catalog.py`. Nguồn/hash gốc nằm trong thư mục nghiên cứu23/11. Hướng r04 quá thiên về ảnh đã được thay thế; không coi số90,81% nền thực của bản đó là tiêu chuẩn phối hợp.
