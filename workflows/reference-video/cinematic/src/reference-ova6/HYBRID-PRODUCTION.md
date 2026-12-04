# Quy tắc phối hợp hình thật và mô phỏng — bắt buộc đọc

**Đã được chọn24/11/2026:** người dùng chấp nhận ba cảnh r05và yêu cầu dựng toàn phim. Giữ chúng làm chuẩn chuyển động/hình, áp theo cơ chế mới chứ không lặp cùng sơ đồ. Bản đầy đủ r06ở `../vingroup-hybrid-film/`; approvalba cảnh không tự động là approvalbản đầy đủ.

24/11/2026. Ghi nhận phản hồi: người dùng bác bỏ việc chuyển qua lại giữa một phim toàn sơ đồ và một phim toàn ảnh. Cần phối hợp theo chức năng giải thích, không theo chỉ tiêu tỷ lệ.

Đọc `docs/video-references/2026-11-24-ova6-motion/TECHNICAL-PLAYBOOK.md` và `SCENE-BY-SCENE.md`. Đây là kết quả quan sát/đo source, không phải model training; giới hạn nghiên cứu ghi trong báo cáo.

1. Với mỗi mệnh đề, xác định người/vật/hành động/trạng thái phải nhìn thấy. Dùng hình thật cho hoạt động hoặc bối cảnh có thật; dùng tài liệu cho bằng chứng số; dùng mô phỏng cho cơ chế/quan hệ/thời điểm.
2. Cho người xem một neo: cùng công trình, cùng tờ hóa đơn, cùng hai lịch. Thêm, chuyển hoặc đổi trạng thái theo lời; giữ lại điều kiện và nghĩa vụ còn tồn tại.
3. Lập `trước → hành động → sau` trước khi viết animation. Chỉ tiêu bay vào, số đếm, camera zoom và một nền ảnh không thay thế được cơ chế.
4. Không mặc định phủ ảnh sau mọi mô phỏng hoặc áp50/50,90% quota. Chuỗi thực tế→mô hình→hệ quả là công cụ biên tập; không phải template cứng lặp mỗi đoạn.
5. Xử lý lớp rõ: bối cảnh, tác nhân, vật, quan hệ, trạng thái, chú thích. Một trọng tâm mỗi nhịp; không hai dòng báo cáo trùng nhau.
6. Hiện nhóm bằng opacity ngắn khi đúng mẫu; chuyển vật khi vật thực sự đổi chủ/vị trí; đổi pose khi có tác dụng. Không bob/bounce liên tục, không ép3D nếu không cần.
7. Footage kho chỉ minh họa đúng hành động được thấy, không gán là giao dịch/cơ sở Vingroup. Nguồn ảnh, license, crop, hash được giữ; không lấy media của mẫu vào phim mới.
8. Không logo/wordmark output. Cú Đèn chuẩn luôn hiện. Giữ nguyên narration/mix/timing hiện tại khi sửa hình.
9. Xem đủ ba cảnh đầu/giữa/cuối với diễn biến thật trước khi xuất dài. Ghi nhận lỗi bằng khung và mốc, sửa mã dùng lại; không ghi technical pass thành aesthetic approval.

Ví dụ kinh tế phải đúng: giấy phải trả không tự sinh ra tiền; thu nhập ghi nhận không mặc nhiên là tiền đã thu; tiền ứng trước không xóa nghĩa vụ; khoản vay mới vừa thêm tiền vừa thêm hạn trả. Cầu tiền dùng số đã đối chiếu, không đoán phần tiền nào trả khoản nợ nào.

Bài học từ mở rộng toànphim: không dùng cùng người mặc áo xanh đại diện khách rồi vô danh hóa thành bêncho vay; giữ nhãn hoặc cùng hình bêncho vay. Minh họa phải trả cần cả giao hàng/nghĩa vụ và trạng thái tiền có thể chưa chi, không chỉ xe chạy. Tài sản lớn cần nhìn thấy việc định giá không tự chuyển thành tiền đúng hạn. Bảnvuông cần chữ cốt lõi đặt độc lập ở cỡ đọc được trênđiệnthoại; chữ nhỏ trong sơ đồ chỉ còn vai trò phụ. Footageinsetkhông che mặt nhân vật hoặc nghĩa vụ cần theo dõi.

24/11/2026 — Ghi đè mới: r07 bị từ chối vì vẫn giống slide. Chỉ16:9 ngang cho mọi xuất mới, không làm bản vuông/dọc theo mặc định cũ. Cảnh phải diễn tiến đúng quan hệ/cùng trạng thái qua cut; nhiều shot hoặc pixel thay đổi không chứng minh hết lỗi slide. Xem workflows/reference-video/VINGROUP_ACTION_FILM.md.
