# Quy trình dựng lại sau sáu phản hồi —24/11/2026

> MỚI NHẤT24/11/2026: người dùng đã từ chối r07 vì vẫn là slide. Tài liệu này giữ làm lịch sử kỹ thuật nguồn/giọng; không phải baseline bố cục được chấp nhận. Chỉ xuất16:9 ngang; các chỉ dẫn bản1:1 phía dưới đã bị thay thế. Đọc VINGROUP_ACTION_FILM.md và dùng renderer mới r08.

Phim r06 bị từ chối. Bản sửa r07 giữ nhận diện giọng OVA6 nhưng viết và tạo lại lời. Không ghi đè bản cũ. Lưu prompt/quy tắc là kiến thức dự án, không huấn luyện lại model.

## Đầu vào và đầu ra

- Batch: `videos/2026-11-23-vingroup-75-ty/r07-directed/`.
- Kịch bản: `vingroup_rebuild_content.py`; runner: `vingroup_directed.py`.
- Remotion: `cinematic/src/vingroup-directed/`; render script: `cinematic/scripts/render-vingroup-directed.mjs`.
- Đọc `cinematic/src/VIDEO-TOOLKIT-REPOS.md` trước công việc. Dùng OpenCV/ffmpeg cho video và kiểm ảnh, VieNeu offline cho lời, ASR hiện có cho timing, Remotion cho đồ họa. Không cài18repo vô ích.

## Viết và giọng

Một câu hỏi: con số75,8tỷ/ngày là gì, tiền và hạn trả phải đọc ở đâu? Hook định danh Vingroup, chỉ tiêu lãi vay cộng phí phát hành, kỳ6T2025. Chi phí → nguồn lợi nhuận → nguồn tiền → hai ngày hẹn → trả lời hook → CTA. Không kéo dài đủ10phút, không truy vết đồng tiền hay suy đoán thanh khoản từ tổng số.

Lời ngắn, nói số bằng chữ và nói nguồn/trang. Đơn vị bảng gốc là triệuVND; số diễn giải tỷVND được ghi rõ. Local OVA6 preset cũ, synthesis native-speed; giữ mỗi take/receipt. ASR và nội suy thời gian từ từ chỉ là chẩn đoán, không xác nhận nghe/phoneme/độ giống.

## Kỹ thuật hình có thể tái sử dụng

1. **Chứng cứ từ ô số thật:** PyMuPDF render PDF upright ở4×. Crop theo tọa độ PDF, không đánh máy lại scan. Ghi PDF hash, pagePDF/pagein, crop và ô số chuẩn hóa trong `assets/evidence.json`. `ReportWindow` vẽ viền chữ nhật theo cue, giữ số gốc; cột2024 không phải mục tiêu. Số quy đổi hiển thị ở vùng riêng. Không khoanh cả khối lớn để che việc sai ô.
2. **Cú có trạng thái:** dùng sprite transparent chính người dùng cung cấp, ánh xạ `poses` theo cụm lời. Hỏi→questioning; phát hiện→idea/surprised; chỉ số→pointer; rủi ro→worried; kết→confident/wave. Không đổi ngẫu nhiên hoặc cười khi nói nghĩa vụ tài chính. Kích thước phải phù hợp nguồn thấp pixel; không phóng cực lớn.
3. **Đồ họa có chiều sâu, ít nhiễu:** SVG isometric nguyên bản, mặt tòa nhà tách sáng/tối, cửa kính gradient, bóng tiếp xúc, giấy và tiền phân lớp. Đây là2D/isometric, không gọi là Three.js hay footage thật. Màu xanh tiền vào, đỏ nghĩa vụ/tiền ra, vàng nhấn. Một hành động chính mỗi cụm lời; nhãn luôn gắn vật thể.
4. **Quá trình, không chỉ thẻ xuất hiện:** chuyển tiền có điểm đi/đến và đổi số dư; vật tư chuyển tới công trình nhưng nghĩa vụ phải trả còn; hóa đơn đến hạn khi tiền chưa về đủ; ngày thu dịch trong khi hạn trả đứng. Một tài sản giá trị không tự thành tiền. Camera/bob/zoom không thay các quá trình này.
5. **Ảnh thực có chức năng:** ảnh TimesCity/CentralPark/OceanPark/VinFast chỉ là ngữ cảnh xác định được, không chứng minh giao dịch. Clip bàn giao chỉ ở câu bàn giao, clip công trình chỉ ở câu công trình; crop và nguồn được lưu. Nối clip vào đúng mô hình cùng hành động, không chèn stock lấp thời gian. Không loop/freeze kéo clip cho đủ lời.
6. **Không logo:** xét cả bảng hiệu, phù hiệu xe, con dấu, watermark và vùng hình chìm. Chọn nguồn/crop thích hợp; không tẩy watermark tác giả để tái sử dụng. Crop bảng tài chính tránh con dấu, giữ dòng/kỳ/đơn vị và attribution.

## Âm thanh và kiểm tra

Âm thật từ bộCC0: whoosh tre của qubodup, Kenney click/tick/scroll/impact/transition. Phân biệt bundled OGG đã trim/normalize với bản gốc; giữ phản hồi tải lỗi, không gọi HTML là ZIP/master. Nhạc Mixkit cũ có nguồn và giấy phép được kiểm lại cho online educational/social video, không phân phối nhạc riêng.

Cue theo cụm lời sau khi khóa take. Whoosh đi trước hành động2frame; khung số có tiếng nét ngắn; cú nhấn có mức thấp hơn lời. Nhạc duck theo năng lượng speech. Không beep tổng hợp, không gắn tiền vào cho thu nhập chỉ mới ghi sổ. Lưu riêng narration/music/SFX/mix và cue/hash/giấy phép.

Kiểm strictTS, toàn bộ chữ/crop, cả cảnh chuyển động đầu/giữa/cuối, proof giọng/hình cùng timeline; phản biện độc lập, sửa lỗi thật rồi xuất. Kiểm full decode/framecount/duration, nguồn và logo của crop thực, phụ đề, không cắt câu chào. Đo LUFS/truepeak trên MP4 cuối cả stereo/mono, mục tiêu khoảng−16LUFS và peak dưới−4dBTP. Lưu5mốc kiểm âm/cue; kỹ thuật không thay thế phản hồi thẩm mỹ của người dùng.

## Chạy

Từ gốc repo: `python -X utf8 -B workflows/reference-video/vingroup_directed.py prepare`, `evidence`, `sfx`. Synthesis dùng Python trong `.cache/vieneu-clone-venv/`, preset OVA6 và HF offline như README giọng; ASR dùng Python có faster-whisper. Chạy `timeline` bằng venv VieNeu có soundfile, sau đó `mix` bằng Python dự án. Không tạo lại take có requesthash trùng.

Trong `cinematic/`: `node scripts/render-vingroup-directed.mjs stills`; `proof --scenes s01,s07,s15,s20,s24`; `full`; thêm `--square` cho1:1. Mỗi lần đổi code phải build bundle mới; `--reuse-bundle` chỉ khi code/assets không đổi. Xuất H.26430fps và AAC; không đổi riêng tốc độ hình/tiếng. Render chỉ dùng public assets cô lập của batch.
