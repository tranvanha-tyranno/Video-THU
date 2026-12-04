# Kiểm tra bản đầy đủ — 24/11/2026

Trạng thái: hoàn thành xuất và kiểm tra cục bộ hai định dạng. Người dùng đã chấp nhận hướngba cảnh r05và ủy quyền làm cả phim; chưa tự ghi thành người dùng đã duyệt mọi chi tiết của r06.

## File thực đã kiểm

| File | Hình | Khung / thời lượng | Âm thanh |
| --- | --- | --- | --- |
| Vingroup-hybrid-16x9.mp4 |1920×1080,30fps|13206/440,2s|−16,08LUFS;−5,23dBTP;LRA1,70LU|
| Vingroup-hybrid-1x1.mp4 |1080×1080,30fps|13206/440,2s|−16,08LUFS;−5,23dBTP;LRA1,70LU|

Full decode đọc toàn bộ khung ở cả hai MP4. Đã so PCMđầu ra với chính WAVmix gốc; tương quan0,9997257 cho cả hai. WAVnguồn có SHA256 `bfab8519334721372fc3084fd0b11689b06e1216b6b96ffc8abc96b2bb1a3dc8`. Không TTSmới, không tăng tốc/giãn thời gian. AACnén lại có bytes khác WAV; đây là kiểm nhận dạng/timing, không tuyên bố nghe liên tục hay đánh giá độ giống giọng bằng tai.

`timing-lock.json` và kiểm timeline xác nhận29đoạn liên tục không gap, lời/caption/cuestart/duration giống bản chốt. TypeScriptstrict/noUnusedLocals vàgitdiffwhitespacecheckđã chạy; chỉ còn cảnh báo CRLF→LF củaGit, không lỗi whitespace. Nguồn mã/cuối vàhash giữ trongsource-snapshot.json; QAhelper cũng được lưu theo batch.

## Hình thực sự đã quan sát

- Trước xuất:4mốc/đoạn main,116khung; xem10sheetmain-all-stills. Có kiểm độc lập từcritic và kiểm lại những cảnh sửa. Với bảnvuông, xem layout ban đầu và các khung riêng sau sửa; nhãn cốt lõi được đặt độc lập38px, phụ đề35px, tránh việc chỉ thu toàn bộ chữ trong sơđồ xuống.
- MP4cuối: xem `main-final-overview-01..03` và `square-final-overview-01..03`, mỗi định dạng đủ29sceneở mốc72%; ghi lại đúng bố cục củafilecuối, không lấyảnhsource thay choexport.
- Mọi28seam ở cảhai định dạng: xem trước1khung/đúngseam/sau7khung,84ảnh mỗi bản, toàn7sheet `main-seams-*` và7sheet`square-seams-*`. Không thấy frame rỗng/ghost2trạng thái hoặc mấtCúở các mẫu này.
- Đầu/giữa/cuối: xem43khung1Hz lấy từMP4cuối của trọn u01/u18/u31 trên4sheet `final-motion-*`; hình cho thấy ảnh→tay tính→hai lịch, báo cáo→nhận vật tư+nghĩa vụ+tiền còn, vàquayTP.HCM→Cú/CTA/câu kết. Cũng xem khungcuối440,167s; câu cuối/khung kết không bị cắt.
- Dòngu18được sửa đúng65.255.311triệuVND; phần tiền giữ không mặc nhiên là nguồnthu từgiấy phải trả. Cảnhu22giữ đúngBÊNCHO VAY. Khungu26không còn clipche mặt; u29giữ ảnh tới khi modelđầu hiện. Dòng nhỏu18đã xác nhận từvideo sửa và MP4cuối là “Còn tiền, nhưng còn nghĩa vụ”, khác stillcũ critic đã nhắc.
- Ba cảnh đã chấp nhận dùng nguyênAccrual/Advance/Delay. SoPNGtừfullrenderer với approvedbundleở9mốc:8/9trùngtừngpixel;1mốc sai khác nhỏ ởrasterchữ, MAD0,174/255, không đổi layout/timing/media. Không ghi thành cả13206khung được so pixel hoặc toànAVđã xem liên tục.

## Tư liệu và logo

Đã xem5ảnh tư liệu và mẫu đầu/giữa/cuối của20clipderivative thực sự chọn (60ảnh, source-video-01..05). `source-video-06` là file lịch sử từ inventorytrước, không tính là bản hiện tại. Giữsource/license/hash/crop trongasset-manifest,render-assets vàghi công. Footage có nhãnminh họa, không gán thành giao dịch/cơ sởVingroup; ảnh tài sản đúng tên chỉ là bối cảnh. Không lấy media hoặc nhạc của phim mẫu vào output.

Phát hiện trước xuất ảnhVF8-sidecòn huyhiệu vàchữ; đã tạoVF8-side-safe với cropmới, tránh cả huyhiệu, VINFAST và chữ trênchảo nền. Bảnraw/cropcũ giữ nguyên; không dùng chúng trongfinal. Xem khungsafe và đoạn xuất ởseamu14. Không thấy logo trong các nguồn/crop/khung đã xem; không gọi kiểm mascot là chứng nhận phát hiện logo tự động.

Cú chuẩn nằm ngoàiSequencecảnh. Đã đo vùng opaque theoPNGchuẩn trên mọi khung: mainMADmedian8,89/max24,15; square27,63/max29,29 ởảnhthu320px. Sai khác bao gồmresample/codec/vịtríphân số; đây là bằng chứng giới hạn về sựhiện diện, không chứng nhận mỹthuật. Khung mẫu/seam đều cóCú; bảnvuông đổi chỗ hơi lên trên đểkhông cắt chân.

## Vòng sửa và lỗi kỹ thuật đã khắc phục

Mainfirstpassvàsquarefirstpassđược giữ. Sửa6đoạn main(u02/u18/u22/u24/u26/u29) theođúng frame; squarexuất lại toànbộlayout. Khi ghép main lần đầu, timebase15360của các đoạnffmpegkhác90000củaRemotionlàmmetadata kéo dài. Bảnđó giữ tên `main-picture-invalid-timescale.mp4` và không giao. Đã chuẩn hóa mỗi đoạn về90000trướcconcat; bảncuối FPS30,440,2s,full decode13206khung và âmthanhkhớp. `repair-ledger.json` ghi phạmvi; ngoài6đoạn, hìnhnguồn được encode lại nên có thể cócodecnoise, không giảpixel-identicaltoànbộ.

Critic độc lập tìm4P1, đã sửa vàkiểm lại trongphạmvi ảnh/source; không còn must-fix đã xác minh sau khi xác nhận dòngu18từexport. Nguồn/giới hạn sốliệu theoCLAIMS-R02, không thêm kết luận đầu tư hay phép đốichiếu tiền chưa biết. Kiểm kỹ thuật và lời phảnbiện khác với người dùng chấpnhận; tấtcảbảncũ vàbằngchứng được giữ.
