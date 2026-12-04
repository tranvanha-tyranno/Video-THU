**24/11/2026 — STATUS: USER REJECTED r08.** Tài liệu bên dưới là lịch sử sản xuất đã bị bác ở cấp hình thức toàn phim, không phải baseline được chấp nhận. Bản mới xem VINGROUP_DOCUMENTARY_FILM.md; được phép viết và thu lại giọng cùng danh tính OVA6.

# Chỉ16:9 và chống tái diễn video dạng slide —24/11/2026

Người dùng từ chối r07 vì vẫn giống slide. Toàn bộ kết luận kỹ thuật/agent review của r07 không xác lập việc đáp ứng thẩm mỹ. Từ đây chỉ xuất1920×1080,16:9 ngang; không tự tạo bản vuông/dọc.

## Cách thay đổi

Giữ exact narration và final mix r07; đây là sửa hình, không tạo thêm giọng. Giữ mọi bản cũ. Batch mới `r08-action-film/`, renderer mới `cinematic/src/vingroup-action-film/`. Không sửa renderer cũ để làm mất hiện trạng bị từ chối.

Thay đơn vị dựng: một đoạn lời12–22giây không tương đương một bố cục. Chia theo động từ và bước giải thích, từ word timing đã có, mỗi shot có vật thể trước, thao tác đang diễn ra và hệ quả sau. Tất cả shot ghi trong `shot-manifest.json`; số shot không phải chứng nhận chất lượng.

- **Ghi sổ:** bút viết đúng tờ giấy rồi đóng dấu ghi nhận; không tự làm tài khoản đầy. Sang ngày trả mới có lệnh chuyển, tiền đi từ tài khoản sang bên nhận và phần tiền còn giảm.
- **Ứng trước:** tiền từ ví người mua tới tài khoản; sau đó vật tư được vận chuyển/lắp vào công trình, phát sinh hóa đơn kỳ sau; tài khoản đầy hơn nhưng nghĩa vụ bàn giao và thanh toán vẫn tồn tại.
- **Khoản vay:** hợp đồng vay, tiền vào và nghĩa vụ trả mới là hai thay đổi khác nhau. Trả nợ cũ không xóa nợ mới. Không gán dòng tổng hợp vào một dự án cụ thể.
- **Hai ngày hẹn:** cùng trục thời gian; ngày thu bị kéo lùi, mốc hạn trả không đổi; dự trữ chuyển tới nghĩa vụ đến hạn trong ví dụ, tài sản vẫn ở nguyên dạng tài sản.
- **Bằng chứng:** mở trang báo cáo, hướng vào đúng dòng/ô số từ ảnh scan thật, bút khoanh tại cụm lời, giữ đủ đọc. Đọc xong chuyển sang diễn biến cần giải thích; không giữ cùng khung bảng trắng suốt đoạn. Trang/kỳ/đơn vị vẫn ghi ngoài và nói trong lời.
- **Nguồn thực:** clip bàn giao đúng câu bàn giao, clip công trình đúng câu công trình, ảnh bất động sản/xe có định danh chỉ là ngữ cảnh. Không tái dùng video mẫu của kênh khác trong output. Không logo/wordmark/watermark.

## Những việc không được dùng để giả vờ đã sửa

Thêm nhiều cut mà mỗi cut vẫn chỉ là thẻ chữ; kéo zoom camera; bob cú; cho token chạy0,6giây rồi đứng10giây; bút chuyển động vô nghĩa; trộn ảnh stock không liên quan; thêm chữ “không slide”; dùng MAD/framecount làm aesthetic pass. Một shot bằng chứng hoặc câu chốt có hold đọc ngắn là cần thiết, phải phân biệt với giữ bố cục suốt lời.

## Kiểm chứng trước khi xuất

1. Đọc111shot như một chuỗi quan hệ trước–sau, đối chiếu từng cụm lời; không suy nghĩa từ nhãn khi hành động vẽ ngược.
2. Render trọn các cảnh đại diện đầu/giữa/cuối với exact audio, lấy mẫu dày0,25–0,5giây và strip quanh chuyển động tiền, vật tư, kỳ hạn. Xem actual pixels, không chấm chỉ qua code.
3. Đo vùng chủ thể loại bỏ cú/phụ đề để tìm đoạn im hình; xét lại các đoạn nghi ngờ. Đo chỉ phát hiện đóng băng, không chứng minh motion có ý nghĩa.
4. Fresh independent critic theo video-director quality rubric; báo rõ phạm vi frame/timing đã kiểm, không giả nghe/xem AV liên tục. Sửa lỗi thật rồi kiểm lại.
5. StrictTS, nguồn/hash/ô số, đúng16:9, full decoded framecount, exact audio correlation, loudness stereo/mono của MP4 cuối, câu cuối còn nguyên.

Runner dựng timeline: `python -X utf8 -B workflows/reference-video/vingroup_action_film.py`. Trong cinematic: `node scripts/render-vingroup-action-film.mjs proof --scenes s01,s07,s15,s20,s24`, `stills`, rồi `full`. Chặn `--square` và `--vertical`. `--reuse-bundle` chỉ sau khi khóa source/assets. Không đồng thời rebuild vào cùng bundle đang render.

## Bài học kiểm tra trạng thái qua cut

Không reset progress của cùng công trình hay ngày hẹn theo thời gian local của shot mới. Trạng thái bền lấy từ thời gian scene/timeline hoặc đầu vào kế thừa: số tầng chỉ tăng, nghĩa vụ còn cho tới khi xử lý, ngày thu đã lùi phải tiếp tục ở sau hạn trả. Hóa đơn trả bằng dự trữ đổi sangđãtrả. Khi tách tổng thành hai phần, tách không gian trước, ẩn tổng rồi mới hiện nhãn thành phần; cấm chồng chữ trong crossfade. Nhãn dài trên hóa đơn bọc2dòng với nền đủ rộng và giữ cỡ chữ, không thu nhỏ để che lỗi. Phản biện và nguồn pixels được lưu trong batch, không gán thành người dùng đã duyệt.
