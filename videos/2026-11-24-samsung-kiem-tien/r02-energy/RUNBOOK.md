# Samsung r02 — bản ngắn sau phản hồi nhịp chậm

R01 bị người dùng từ chối, được giữ nguyên ngoài thư mục này. R02 có lời mới992token/16unit,236,766667giây,7103frames/30fps/1920×1080. Cùng preset OVA6local native speed, không tăng tốc file.

## Tái tạo

Giữ timeline/takes đã lưu. Chạy từ gốc repo:

```powershell
python -X utf8 -B workflows/reference-video/samsung_energy_sound.py
node workflows/reference-video/cinematic/scripts/render-samsung-energy.mjs full --bundle-name master-bundle --concurrency 2
python -X utf8 -B workflows/reference-video/samsung_energy_delivery.py mux
python -X utf8 -B workflows/reference-video/samsung_energy_delivery.py qa
```

`prepare` và `speak` chỉ dùng cho lời mới có review đúng phiên bản; không chạy prepare vào một bản đã khóa vì sẽ tạo lại editorial-map pending. TTS local dùng .cache/vieneu-clone-venv/Scripts/python.exe và HF_HOME=.cache/vieneu-models; các preset/receipt trong repo. Không gọi dịch vụ trả phí.

Timeline ghi86shot theo lời; phaseStart giữ đồng hồ hành động qua các góc cận, không reset inventory/coin/acceptance ở cut. Sound-cues ghi actualtrimmedonset, tiếp xúc, đường source/quyền/hash và mức RMS tương đối.

board-intra.mp4 là bản dẫn xuất CFR30allI từ board.mp4 sau lỗi compositor ở source2,2s. Giữ cả bản cũ/log lỗi. Render cuối dùng cache512MiB,1offthreadworker,2concurrency để giữ bộ nhớ; kiểm full decode vẫn cần trên master. Không suy lỗi cache thành lỗi/thiếu quyền nguồn.

Review độc lập ở review/R01-REJECTION-DIAGNOSIS.md,NEW-SCRIPT-REVIEW.md,R02-SOURCE-CRITIC.md,R02-PROOF-CRITIC.md. Các proof/still đầu có lỗi đã sửa được giữ, không gán thành bản cuối. Nguồn số gốc và media nằm ở batchcha; manifest/derivative/timeline r02 giữ riêng. Không phân phối raw stock.

Đầu ra để người dùng xem/phản hồi; kỹ thuật/agentreview không phải người dùng duyệt. Không đăng/commit/push.
