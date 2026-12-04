> Status 23/11/2026: **r01 rejected by user** for insufficient real images and poor prose. This document records reproduction of that retained version. Current upgrade uses `vingroup_upgrade.py`, `vingroup_upgrade_content.py`, `cinematic/src/vingroup-upgrade/`, batch `r02/` and [OVA_PROJECT_PROMPT.md](OVA_PROJECT_PROMPT.md). New work has independent review and remains pending user feedback.

# Vingroup — OVA-6, 23/11/2026

Người dùng yêu cầu video chủ đề “Vingroup mỗi ngày75tỷ tiền lãi — mình đọc báo cáo tài chính để bạn không phải đọc”, dài dưới10phút. Hướng bắt buộc là OVA-6, preset giọng OVA-6 đã clone và cú chuẩn xuyên suốt.

## Nguồn và giới hạn nội dung

Batch: `videos/2026-11-23-vingroup-75-ty/`.

- Dùng **bản hợp nhất soát xét6T2025** làm mốc chính. Dựng lại khoảng75,8tỷ/ngày từ13.716,558tỷ chi phí lãi vay **và phát hành**, chia181ngày.
- Thuyết minh32 tách riêng12.650,399tỷ lãi vay và1.066,159tỷ chi phí phát hành. Riêng lãi vay bình quân69,9tỷ/ngày; tiền lãi thực trả12.085,142tỷ/181≈66,8tỷ/ngày.
- Dòng tiền kinh doanh thuần70.748,727tỷ **đã trừ** tiền lãi trả/thuế nộp. Không trừ thêm lãi lần nữa và không gọi nó là tổng tiền thu vào.
- Tăng các khoản phải trả65.255,311tỷ là điều chỉnh vốn lưu động; không tự quy toàn bộ thành chậm trả nhà thầu hoặc một nguồn tiền khách hàng cụ thể.
- Dòng tiền đầu tư−93.033,873tỷ không chỉ là xây dựng/nhà máy. Thu đi vay130.466,811 và trả gốc78.157,850 là hai dòng gộp; không chứng minh khoản vay cụ thể tài trợ một khoản chi cụ thể.
- Các báo cáo tháng7 và bản soát xét tháng8 có số khác nhau; không ghép phiên bản.12.650 và13.716 trong thuyết minh là hai phạm vi, không tự coi là điều chỉnh sau soát xét.
- Có cập nhật nhãn “chi phí đi vay”28.830,387tỷ của9T2026 và trạng thái báo cáo quý, không suy so ngang hay gọi75là hóa đơn hiện tại.
- Nguồn chính xác, PDF/hash, trang và phép tính ở `research/FACTS.md`/`claims.json`. Báo cáo là scan: OCR có lỗi, phải xem trang thực.

## Dựng và tiếng

36cảnh,2166đơn vị cách trắng tiếng Việt. Thời lượng timeline thực đo511,6giây,15348khung,30fps; không ép dài đủ10phút. Kiểm tra file cuối trong `qa/` trước khi coi xuất hoàn tất.

- Nội dung gốc và metadata hình: `vingroup_ova6_content.py`.
- Pipeline chuẩn bị/giọng/căn/mix: `vingroup_ova6.py`.
- Dựng: `cinematic/src/vingroup-ova6/`, entry riêng; không thay các renderer cũ.
- Tài sản2D dùng chung ở `art.tsx`: phố, ngân hàng, cần cẩu, nhà máy, xe, người, tiền chuyển đi/về. Chuyển trạng thái theo tiến triển câu.
- Cú do người dùng cung cấp được tách thành18PNG ở `cinematic/src/assets/mascot-owl/sprites/`, giữ mắt trắng và nguyên bản. Lớp cú ở ngoài lớp fade từng cảnh, kể cả khung đầu/cuối.
- Source-document cutaways hiển thị dòng thật; số chính xác làm lớn, ghi rõ đơn vị bản scan là triệu VND, số chuyển đổi trên hình là tỷ.
- Lịch181ngày hiển thị6tháng31/28/31/30/31/30. Biểu đồ cấu phần lãi/phát hành dùng đúng tỷ lệ, không cột trang trí lệch tỷ trọng.
- Giọng: `audio/voice-clones/ova6/voice-preset.json`, VieNeu-TTS3.8.5 v3TurboCPU/ONNXfp32. Từng take cache theo exact text/hash; không time-stretch và không ghi đè take khác request.
- ASRsmallCPUlocal chỉ là chẩn đoán. Số dạng181/75,8/12.650 được mở về token tiếng Việt trước khi căn; cue không khớp dùng lân cận từ căn toàn câu, có ghi phương pháp ước tính. Không gọi là căn phoneme xác minh.
- Nhạc/hiệu ứng là file thu sẵn, nguồn/license/hash giữ ở `audio/asset-manifest.json`; track mở trở lại ở cuối, duck theo tín hiệu lời. Các cut theo câu nói, không ép beat nhạc làm sai nghĩa. Không nhạc/SFX mô phỏngbeep.

## Chạy lại

Từ repo:

```powershell
python -X utf8 workflows/reference-video/vingroup_ova6.py prepare
$env:HF_HOME = Join-Path (Get-Location) '.cache/vieneu-models'
$env:HF_HUB_OFFLINE = '1'
& '.cache/vieneu-clone-venv/Scripts/python.exe' -X utf8 -B workflows/reference-video/vingroup_ova6.py speak
python -X utf8 workflows/reference-video/vingroup_ova6.py align
python -X utf8 workflows/reference-video/vingroup_ova6.py timeline
python -X utf8 workflows/reference-video/vingroup_ova6.py mix
```

Từ `workflows/reference-video/cinematic/`:

```powershell
node scripts/render-vingroup-ova6.mjs proof
node scripts/render-vingroup-ova6.mjs final
```

Từ repo sau khi picture đã xong:

```powershell
python -X utf8 workflows/reference-video/vingroup_ova6_qa.py mux
python -X utf8 workflows/reference-video/vingroup_ova6_qa.py verify
python -X utf8 workflows/reference-video/vingroup_ova6_qa.py mascot
python -X utf8 workflows/reference-video/vingroup_ova6_qa.py archive
```

Không muaAPI, không tự publish. Nguồn nhạc giữ local theo giấy phép; không coi intermediate mix là stock được phân phối độc lập.

## Kiểm và diễn giải

Rà độc lập đã đọc đủ lời, yêu cầu sửa rồi đọc lại bản sửa. Giữ cả hai lượt ở batch. Kiểm scalar/hash không thay cho chất lượng nội dung.

ScopedTypeScript của entry mới qua. Lệnh `npx tsc --noEmit` toàn project báo các biến không dùng ở những file `apec-2026/charts.tsx` và `maps.tsx` có sẵn; không sửa nhánh cũ ngoài phạm vi. Python syntax và `git diff --check` được kiểm trong quá trình dựng.

Frame/clip proof và các ảnh xuất thật kiểm bố cục/chuyển trạng thái. Full decode kiểm đủ khung; loudness đo chính MP4; mascot-region template scan hỗ trợ kiểm liên tục. Những việc này không tương đương nghe/xemAVliên tục, độ giống giọng, chất lượng thẩm mỹ hay người dùng duyệt. Ghi rõ phạm vi trong `qa/FINAL-QA.md`; bản mới chờ phản hồi.
