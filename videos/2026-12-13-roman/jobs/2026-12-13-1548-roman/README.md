# Vì sao NASA muốn “tắt” một ngôi sao?

Bản TikTok tiếng Việt ngày 13/12/2026 dùng logo V do người dùng cung cấp. Mở [MP4](exports/Roman-Tat-mot-ngoi-sao-9x18.mp4), [phụ đề rời](exports/Roman-Tat-mot-ngoi-sao-9x18.srt), [ảnh bìa](exports/Roman-cover.jpg) và [bài đăng](exports/Caption-TikTok.txt). Chưa đăng lên mạng xã hội.

## Hồ sơ dựng

- [Bảng phân cảnh](STORYBOARD.md), [nguồn](SOURCES.md), [lời dẫn](src/loi-goc.txt), [phiên âm](src/loi-phien-am.txt), [mốc đọc](timeline.json), [mốc âm thanh](src/cues.json), [mốc phụ đề](src/captions.json).
- [Remotion](../../../../workflows/reference-video/cinematic/src/roman/index.tsx) gồm năm cảnh với điểm cắt ở khung 410, 807, 1140, 1625. Hoạt họa GPU nằm trong [space.frag](src/space.frag). Đồ họa còn lại là SVG và React. Ảnh gốc được giữ riêng.
- Từ thư mục công việc này, dùng Python 3.11 để chạy lần lượt src/media.py, src/plates.py all, src/align.py, src/sound.py và src/subtitles.py với kho media và các lượt giọng có sẵn. Các tệp lớn do dự án bỏ qua trong Git vẫn có ở máy dựng. Xem mã và thư mục .vendor để biết phụ thuộc cục bộ.
- Chạy lệnh sau trong PowerShell từ thư mục công việc để mở Studio. Chọn composition Roman.

~~~powershell
$job = (Get-Location).Path
$public = Join-Path $job '.renders/public'
Set-Location '../../../../workflows/reference-video/cinematic'
& node_modules/.bin/remotion.cmd studio src/roman/index.tsx --public-dir="$public" --no-open
~~~

Để xuất lại bằng bộ công cụ hiện có, chạy các lệnh dưới đây tại thư mục cinematic sau khi đặt các biến ở trên. Tệp xuất lại nằm ở renders. Bản phát hành trong exports được lưu riêng.

~~~powershell
& node_modules/.bin/remotion.cmd render src/roman/index.tsx Roman "$job/renders/roman-hq.mp4" --public-dir="$public" --browser-executable="C:/Program Files/Google/Chrome/Application/chrome.exe" --concurrency=3 --codec=h264 --crf=16 --jpeg-quality=95 --color-space=bt709 --pixel-format=yuv420p
Set-Location $job
python src/master.py
~~~

## Kiểm tra bản bàn giao

- [Dữ liệu MP4](logs/probe.json) ghi 1080 × 2160, H.264, BT.709, 30 fps, 1.800 khung, 60 giây. AAC stereo 48 kHz. FFmpeg giải mã toàn bộ không báo lỗi. Hai đường hình và tiếng cùng dài đúng 60 giây.
- [Mức âm](logs/master.json) sau nén là −16,39 LUFS và −4,58 dBTP. Độ trễ tương quan ở 16 kHz bằng 0 mẫu. Mức đỉnh của lượt AAC đầu cao hơn mục tiêu nên đã chỉnh lại trước khi lưu.
- [Kiểm từng khung](frames/master/review.json) cho 360 khung quay thật khớp vùng giữa với nguồn, bằng 20% thời lượng. Kiểm tra vùng logo so với khung đầu cho tương quan nhỏ nhất 0,9953. Chuỗi đo và ảnh tĩnh được tính riêng.
- [Phát thử tự động](logs/phone-playback.json) ở 360 × 720 trong Chrome trên máy dựng đã đến cuối, báo 0 khung bị rớt. Đã xem các [mẫu khi phát](frames/master/playback.jpg) và 56 mẫu từ bản xuất, gồm ba đoạn quay có mô phỏng. Có bản thử ở renders/proof.mp4. Bản chính đã giảm chói, sửa chuyển cảnh phòng sạch và chuyển động gương thứ hai.
- Kiểm lời bằng nhận dạng tự động qua [bản ghi](logs/asr-master.json). Nhận dạng còn lẫn một số âm, nhất là “che”, “chụp”, “đom đóm” và tên riêng. Phụ đề theo đúng lời gốc. Chưa xác nhận bằng cách nghe thủ công liên tục hoặc thử trên thiết bị TikTok thực.
