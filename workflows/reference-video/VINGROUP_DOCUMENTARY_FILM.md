# Vingroup r09 — phối hợp cân bằng cảnh thực và mô phỏng

24/11/2026 — LATEST BALANCED HYBRID / USER CONTEXT DOCUMENT: User explicitly rejected the photo-led r09 attempt: real images and simulations must be combined without leaning wholly toward either. This supersedes the photo-led/collage label in earlier r09 notes. Use substantial unfolding native simulations (characters, construction, cash receipt/payment, invoices, obligations, deadlines) AND semantically matched real photos/action footage; photos with labels/arrows do not count as the simulation half. Original report scans form a third evidence mode, not real-world action footage. User then said to continue the context of Downloads/01.1 đã sửa  CÂU LỆNH TỔNG - dán vào chat mới - Sao chép.md: apply Cú Đèn’s warm mình–bạn tone, OVA miniature cast/world, Baloo2/BeVietnamPro and fixed introduction/farewell. Latest direct no-logo, only16:9, under10min requirements override conflicting logo/square/10–12min defaults. Existing full-remake authorization persists; do not restart topic selection or infer publishing/course-promotion authorization from the attached document. Preserve older rejected stages. Read VINGROUP_DOCUMENTARY_FILM.md and the r09 hybrid-balance review.


24/11/2026. Người dùng bác r08 và yêu cầu làm lại toàn bộ thành một dạng mới. Đây là batch mới được phép viết và thu lại giọng cùng danh tính OVA6; không phải bản sửa hình giữ nguyên timing r08. Giữ mọi bản cũ. Không tự đăng, commit, push hoặc gửi nội dung ra kênh khác.

## Hướng dựng đang thực hiện

Chỉ1920×1080/30fps,16:9ngang, dưới10phút. Cú Đèn từ bộ18biểu cảm do người dùng cung cấp hiện liên tục. Không logo, wordmark, watermark hoặc nhận diện kênh khác trong hình. Ảnh và clip có nguồn/license/hash/crop; không dùng media của kênh tham khảo trong output.

Một căn hộ minh họa nối việc xây, nhận tiền trước, nhận vật tư, bàn giao, phải thu và hạn trả. Cảnh thật thể hiện đúng đối tượng/hành động; mô phỏng làm rõ quan hệ không thể nhìn thấy, rồi trả hệ quả về cùng công trình. Không coi ảnh stock là dự án hay giao dịch cụ thể của Vingroup. Ảnh tài sản thật chỉ xác lập bối cảnh, không chứng minh tiền ở đâu hoặc thanh toán bị chậm.

Không dùng lại cream-stage/book/vault/coins của r08. Cũng không thay chúng bằng ảnh nền+headline17giây. Một cảnh phải tiến triển theo ý: quan sát/đặt câu hỏi → nguồn hoặc hành động → kết quả/giới hạn. Thay bố cục có lý do, cho heading cũ rời khi chuyển ý, giữ điểm neo của đối tượng. Nhãn xuất hiện, slight zoom, bob cú, nhiều sceneID hay nhiều frame khác nhau không chứng minh đã thoát slide.

Các khoản báo cáo được lấy từ scanPDF gốc, khoanh đúng ô2025, ghi kỳ/đơn vị triệuVND gốc và tỷVND diễn giải, trang in/PDF. Lời đọc phải nói nguồn/trang. 75,8tỷ/ngày là bình quân **chi phí lãi vay cộng phí phát hành** trong181ngày6T2025, không phải lệnh chi mỗi ngày. CFF53.903,711tỷ khác chênh grossvay−trảgốc. Tiền tài trợ ghi nhận không chứng minh ngày thu hoặc số dư còn lại; các khoản phải trả đã nằm trongCFO, không cộng lần hai hoặc coi tự động là nợ quá hạn. Lợi nhuận dương được nói định tính để giảm thêm số phải nhớ.

## Nguồn và trách nhiệm

- Script: `vingroup_documentary_content.py`,19đoạn, được đọc đầy đủ và đối chiếu5trang tài chính gốc bởi Planck; exactreview trong batch.
- Main: `vingroup_documentary.py`, localOVA6, ASR/timing, assets, mix, index/entry, runner, QA, delivery.
- Franklin: `cinematic/src/vingroup-documentary-film/art.tsx`, `scenes.tsx`, art-direction review.
- Godel: đánh giá độc lập cấp phim và actualproofs. Tự đọc code hoặc đóng lỗi chữ không phải film-level verdict.
- Reference study: `docs/video-references/2026-11-24-ova6-motion/`. Học quan hệ cảnh thật–cơ chế–hệ quả, không sao chép footage/nhạc hoặc nói rằng đã huấn luyện model.

## Cách chạy

Đọc kho18repo công cụ trước mọi tác vụ video. Pipeline hiện dùng Remotion/ffmpeg/OpenCV/Pillow/fitz và localVieNeu/Whisper, không cài cả18repo vô ích.

Từ project root:

```powershell
python -X utf8 -B workflows/reference-video/vingroup_documentary.py prepare
python -X utf8 -B workflows/reference-video/vingroup_documentary.py evidence
$env:HF_HOME=Join-Path (Get-Location) '.cache/vieneu-models'
$env:HF_HUB_OFFLINE='1'
.cache/vieneu-clone-venv/Scripts/python.exe -X utf8 -B workflows/reference-video/vingroup_documentary.py speak
python -X utf8 -B workflows/reference-video/vingroup_documentary.py align
python -X utf8 -B workflows/reference-video/vingroup_documentary_assets.py
.cache/vieneu-clone-venv/Scripts/python.exe -X utf8 -B workflows/reference-video/vingroup_documentary.py timeline
python -X utf8 -B workflows/reference-video/vingroup_documentary.py mix
```

`speak` cache theo exacttext/preset/model-seed; không ghi đè take khác. Khi có chỉnh sửa được phối hợp, archive take cũ cùng receipt/ASR, cập nhật review/hash trước take mới. Native48kHz, không kéo tốc giọng hay hình độc lập. ASR nhận sốdigits phải mở rộng trước so khớp. Cue dựa wordtiming/interpolation, không phải phoneme đã nghe xác minh.

Trong `workflows/reference-video/cinematic/`:

```powershell
npx tsc --noEmit --strict --noUnusedLocals --esModuleInterop --jsx react-jsx --moduleResolution node --target es2022 --skipLibCheck src/vingroup-documentary-entry.tsx
node scripts/render-vingroup-documentary.mjs proof --scenes n01,n07,n09,n10,n12,n16,n19
node scripts/render-vingroup-documentary.mjs stills
node scripts/render-vingroup-documentary.mjs full --concurrency 4
```

Mỗi snapshot dùng `--bundle-name` riêng, không rebuild bundle đang render. `--reuse-bundle` chỉ dùng khi source/media/timeline đã freeze. Runner chặn square/vertical.

Sau picturefull, từ root: `vingroup_documentary_qa.py export`, rồi `final`. Kiểm color/timebase của stream thực trước chuẩn hóa sangBT709limited/90ktimebase. Đo loudness MP4 cuối cảstereo/mono, target~−16LUFS/TP<−4. Giọng ưu tiên hơnSFX/nhạc; chỉ file recorded thực cólicense, không synthbeep. Cues theo động từ/ô nguồn, không ép lời chạy theo beat.

## Trước khi giao

Xem movingproofs nguyên đoạn ở đầu/giữa/cuối với timing/audio thực; trích frame dày, nhìn cả chuỗi chứ không contact sheet đẹp đơn lẻ. Kiểm thứ tự trao chìa khóa, tiền vào/trả, ngày thu trượt qua hạn cố định, nghĩa vụ còn lại, trạng thái không reset qua cut. Nguồn không biến mất trước khi nói xong, chữ/số không chồng. Xem toàn bộ19scene và seam của master; kiểm full decodedframecount, đúngaspect, câu cuối còn đủ, khônglogo và đúngcue.

Ghi rõ cái gì đã xem ảnh mẫu, tríchframe, đọcASR, đo âm, hoặc nghe/xemAVliên tục. Mỗi loại có giới hạn riêng. Không nói “đã nghiên cứu toàn bộ”, “giọng đã đạt”, “người dùng đã duyệt” dựa vào nguồn/hash/tests/critic. Userapproval của r09 luôn pending cho tới phản hồi trực tiếp. Rejection r08 và proofv1 chưa đạt phải còn trong lịch sử.


## Local wordmark repair

Final encoded review caught a red ASLshirt mark in n07/n08, with n14 reusing the same source. Create a right-side source derivative only after normalizing the actual1280×720clip to1920×1080; otherwise FFmpeg silently clamps an out-of-bounds crop. Preserve raw source and failed derivative evidence; inspect actual derivative frames. `vingroup_documentary_repair.py prepare`, then cinematic renderer `repair --scenes n07,n08,n14 --bundle-name logo-repair2 --output-name logo-repair2`, then `vingroup_documentary_repair.py splice`. Keep original encode under exports/archive-before-wordmark-repair. All patch/keep segments are encoded in the same BT709limited/30fps/90ktimebase; full decode and exported audio checks must run again. This is a picture correction, not new voice authorization.
