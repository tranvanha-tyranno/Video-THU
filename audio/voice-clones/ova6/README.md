# OVA-6 — giọng clone local

Người dùng yêu cầu trực tiếp ngày 23/11/2026: clone giọng narrator trong video OVA-6 bằng VieNeu-TTS đang dùng trong repo. Giữ preset riêng `ova6-reference-local`, không thay preset Nhật Phong.

**Đã tạo preset và hai mẫu lời mới**, 11,55 giây và 6,48 giây, mono 48 kHz. Mẫu thứ hai nạp preset ở tiến trình mới, `HF_HUB_OFFLINE=1`, không enroll lại. Chưa có đánh giá độ giống bằng nghe hoặc phản hồi duyệt từ người dùng.

ASR mẫu đầu khớp 95,83% token với exact text và nhận “Sư tận tầm” ở chỗ kịch bản “Sự tận tâm”; đây là sai lệch cần nghe kiểm tra, chưa kết luận lỗi phát âm chỉ bằng ASR. Đoạn tham chiếu sau denoise được ASR nhận đúng 100% token với câu đã ghi. Xem `qa.json` và `qa-reloaded.json`.

## Tài sản

- `reference-mixed.wav`: đoạn 131,15–136,25 giây từ bản video người dùng cung cấp, mono 48 kHz.
- `source.json`: nguồn, thời gian cắt, nội dung tham chiếu và SHA-256.
- `reference-denoised.wav`: kết quả xử lý bằng denoiser của VieNeu. Tên denoised không có nghĩa là tách lời sạch tuyệt đối khỏi nhạc.
- `voice-preset.json`: speaker embedding và reference codes để nạp lại, không phải mô hình đã fine-tune trọng số.
- `sample-new.wav`: lời mới, không phải phát lại hay ghép lời nguồn.
- `sample-new.json`: exact text, model/version/backend/seed, thời lượng và checksum của lần tạo.
- `sample-reloaded.wav`: câu thứ hai được tạo ở tiến trình mới từ preset lưu sẵn, kiểm tra khả năng tái sử dụng offline.

## Chạy lại

Từ gốc repo trong PowerShell:

```powershell
$env:HF_HOME = Join-Path (Get-Location) '.cache/vieneu-models'
$env:HF_HUB_OFFLINE = '1'
& './.cache/vieneu-clone-venv/Scripts/python.exe' -X utf8 -B audio/voice-clones/ova6/run.py --text 'Nội dung tiếng Việt cần đọc.' --output output/ova6-moi.wav
```

Dùng VieNeu-TTS 3.8.5, v3 Turbo, CPU/ONNX, fp32, 4 threads, seed 42. Lần đầu nạp model cần mạng, những lần sau mới đặt offline. Không ghi đè output cũ. Script nạp preset khi đã tồn tại; chỉ enroll lại khi preset chưa có.

Chất giọng và độ tự nhiên cần nghe so sánh với đoạn gốc. Kiểm tra tín hiệu và ASR chỉ xác nhận file hợp lệ/nội dung nhận dạng, không xác nhận giống hoàn toàn hay người dùng đã duyệt.

API tham khảo: [VieNeu-TTS chính thức](https://github.com/pnnbao97/VieNeu-TTS/blob/main/README_PYPI.md).
