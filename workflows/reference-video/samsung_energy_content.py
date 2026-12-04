"""Samsung r02: shorter story, direct language, clause-timed action beats."""
TITLE='Samsung kiếm tiền thế nào? Vì sao 3 tháng lãi hơn cả một năm?'
QUESTION='Vì sao lãi hoạt động quý I/2026 vượt cả năm 2025?'
THESIS='Phía linh kiện mới kéo cú nhảy: nhu cầu AI, bộ nhớ khan cung, giá bán và sản phẩm giá trị cao.'
SCENES=[]
def add(kind,title,text,poses,shots):
 SCENES.append(dict(id=f'e{len(SCENES)+1:02}',chapter=(len(SCENES)//4)+1,kind=kind,title=title,text=text,poses=poses.split(','),actions=[q[1] for q in shots[:4]],shots=[dict(phrase=q[0],action=q[1],view=q[2]) for q in shots]))
add('hook','Một quý vượt cả năm',
'Samsung Electronics lãi hoạt động năm mươi bảy phẩy hai nghìn tỷ won chỉ trong quý một năm hai nghìn không trăm hai mươi sáu. Cả năm trước: bốn mươi ba phẩy sáu nghìn tỷ. Hai báo cáo kết quả, cùng ở trang năm, cho thấy sự chênh lệch ấy. Điện thoại bán chạy đến thế sao? Cánh cửa dẫn đến khoản lãi lớn nhất lại nằm phía sau quầy điện thoại.',
'04-surprised,05-questioning,11-point-right',[
('Samsung Electronics','Quý một bật vượt mốc năm','hook'),('Cả năm trước','Đối chiếu hai trang báo cáo','source-pair'),('Điện thoại bán chạy','Người mua đặt máy lên quầy','shop'),('Cánh cửa','Cửa quầy bật mở dẫn vào linh kiện','portal')])
add('intro','Vào phía sau quầy',
'Mình là Cú Đèn của Sự Thật Ẩn Giấu. Đây là thông tin được chúng tôi tổng hợp từ nhiều nguồn, chỗ nào chưa đúng bạn góp ý ở phần bình luận giúp mình nhé. Mình bắt đầu nhé.',
'12-waving,01-normal,14-point-up',[
('Mình là Cú Đèn','Cú chào giữa phố đêm','host'),('Đây là thông tin','Điện thoại tách phần lưng','explode'),('chỗ nào chưa đúng','Theo linh kiện vào xưởng','factory'),('Mình bắt đầu','Cận bộ nhớ thành cảnh tiếp','chip-close')])
add('shop','Tiền đến từ hai phía',
'Anh Lương mua một chiếc máy, Samsung có tiền từ thiết bị hoàn chỉnh. Ti vi, đồ gia dụng cũng đi theo phía này. Nhưng một khách hàng khác chẳng cần chiếc điện thoại nào. Họ đặt mua linh kiện để làm thiết bị và hệ thống của chính họ. Cùng một hãng, hai phía khách hàng.',
'01-normal,05-questioning,11-point-right',[
('Anh Lương','Thẻ chạm, máy sang tay người mua','purchase'),('Ti vi','Ba thiết bị chuyển tới các nhà','devices'),('Nhưng một khách hàng','Đơn doanh nghiệp đẩy vào xưởng','order-in'),('Họ đặt mua linh kiện','Khay chip giao cho khách doanh nghiệp','deliver')])
add('ds','Khoản lãi ở phía nào?',
'Và quý này, phía sau kéo rất mạnh. Trang sáu tài liệu kết quả quý một của Samsung ghi mảng bán dẫn lãi hoạt động năm mươi ba phẩy bảy nghìn tỷ won. So với năm mươi bảy phẩy hai của toàn công ty, nó chiếm gần hết bức tranh. Muốn tìm động cơ, mình phải nhìn vào linh kiện.',
'14-point-up,16-confident,11-point-right',[
('Và quý này','Bán dẫn chiếm phần lớn lợi nhuận hoạt động','engine'),('Trang sáu','Trang nguồn trượt vào, đóng khung53,7','evidence-ds'),('So với','Phần bán dẫn lấp phần lớn thanh lợi nhuận','share'),('Muốn tìm động cơ','Camera theo khay bộ nhớ','chip-close')])
add('mx','Điện thoại chưa phải câu trả lời',
'Trong khi đó, điện thoại và mạng viễn thông gộp lại lãi hoạt động hai phẩy tám nghìn tỷ won, ở trang mười cùng tài liệu. Quầy điện thoại vẫn làm ra tiền. Nhưng nếu chỉ đếm máy bán được, mình sẽ tìm sai chỗ tạo cú nhảy. Samsung cho biết bộ nhớ đạt kết quả kỷ lục trong quý này.',
'05-questioning,14-point-up,06-idea',[
('Trong khi đó','Trang10, đóng khung2,8','evidence-mx'),('Quầy điện thoại','Người bán nhận thanh toán','purchase'),('Nhưng nếu','Điện thoại nhường trung tâm cho khay chip','portal'),('Samsung cho biết','Khay bộ nhớ vào hệ thống','rack')])
add('ai','AI kéo nhu cầu bộ nhớ',
'Samsung nêu nhu cầu AI là một động lực. Phòng máy cần bộ xử lý mạnh, nhưng bộ xử lý không làm việc một mình. Dữ liệu phải được đưa đến liên tục. Thử nhìn người thợ này: máy đã sẵn sàng mà nguyên liệu cứ đến nhỏ giọt. Đứng chờ là phí cả cỗ máy. Với hệ thống AI, bộ nhớ và đường truyền dữ liệu cũng quan trọng như vậy.',
'06-idea,05-questioning,14-point-up',[
('Samsung nêu','Cắt hành động phòng máy thật','media-room'),('Phòng máy cần','Kỹ thuật viên gắn khay vào máy chủ','rack'),('Dữ liệu phải','Dữ liệu đi vào bộ xử lý','feed'),('Thử nhìn','Bộ xử lý dừng do hàng chờ hẹp','bottleneck'),('Đứng chờ','Công việc mắc ở cổ chai','bottleneck')])
add('hbm','Bộ nhớ theo kịp cỗ máy',
'Vì thế, khách hàng cần loại bộ nhớ đưa được nhiều dữ liệu thật nhanh. HBM xếp chồng các lớp bộ nhớ và nối chúng với nhau. Dữ liệu đến kịp, bộ xử lý bớt phải chờ. Samsung bán bộ nhớ cho nhu cầu ấy, cùng những loại dùng trong máy chủ và thiết bị khác. Không phải toàn bộ khoản lãi bán dẫn đều đến từ riêng HBM.',
'14-point-up,06-idea,16-confident',[
('Vì thế','Đổi góc cận đường cấp dữ liệu','feed'),('HBM xếp chồng','Các lớp ghép và nối xuyên tầng','stack'),('Dữ liệu đến kịp','Mở bốn đường, tác vụ hoàn thành','bandwidth'),('Samsung bán','Khay bộ nhớ đi tới nhiều khách','deliver'),('Không phải toàn bộ','Trở lại các loại linh kiện trong xưởng','chip-close')])
add('orders','Đơn tăng, hàng chưa kịp',
'Nhưng nhu cầu tăng không có nghĩa ngày mai đã có đủ hàng. Ba khay phù hợp, bốn người muốn mua. Ba khay giao hết, người thứ tư vẫn chờ. Khi khách cần mà hàng chưa tăng kịp, người bán có vị thế tốt hơn về giá. Samsung cũng nêu giá bán thuận lợi trong kết quả quý này.',
'05-questioning,04-surprised,14-point-up',[
('Nhưng nhu cầu','Đơn dồn tới xưởng','order-in'),('Ba khay phù hợp','Ba chip đối diện bốn đơn','shortage'),('Ba khay giao hết','Ba lần chuyển tới đúng bàn tay','three-deliveries'),('người thứ tư','Kho hết, khách cuối giữ đơn chờ','waiting'),('Khi khách cần','Giá nhích lên bên lô có thể giao','price-power')])
add('margin','Giá nhích, lãi bật',
'Giá nhích lên thì lãi nhích tương ứng thôi à? Chưa chắc, bạn xem phép tính giả định này. Cùng một lô hàng, bán được một trăm, chi phí tám mươi, còn hai mươi. Giờ vẫn lô ấy, bán được một trăm hai mươi, chi phí giữ tám mươi. Phần còn lại thành bốn mươi. Doanh thu tăng hai mươi phần trăm, phần lãi tăng gấp đôi.',
'05-questioning,14-point-up,04-surprised',[
('Giá nhích','Người mua hỏi, khay hàng giữ nguyên','margin-question'),('Cùng một lô','Một trăm tách thành80chi phí và20lãi','margin-base'),('Giờ vẫn lô ấy','Thêm20tiền vào cùng lượng hàng','margin-raise'),('Phần còn lại','20biến thành40 bằng phần tăng thêm','margin-result')])
add('cost','Phần lãi không tự tăng mãi',
'Chị Tằn kéo hóa đơn lại: còn tiền điện, vật liệu và sản xuất thì sao? Đúng, nếu chi phí cũng tăng, phần lãi sẽ co lại. Samsung còn phải chọn bán loại sản phẩm nào. Bán được nhiều bộ nhớ giá trị cao hơn có thể cải thiện kết quả, nhưng làm sản phẩm khó hơn cũng tốn kém hơn. ',
'05-questioning,07-worried,14-point-up',[
('Chị Tằn','Hóa đơn trượt vào, nhân vật đỡ lấy','bill'),('Đúng, nếu','Chi phí lấy bớt tiền từ ngăn lãi','cost-rise'),('Samsung còn phải','Chuyển một vị trí sang bộ nhớ xếp tầng','mix'),('Bán được nhiều','Khay giá trị cao giao tới khách','deliver')])
add('factory','Sao không làm thêm ngay?',
'Vậy cứ xây thêm xưởng là xong? Nút tăng sản lượng không dễ bấm như thế. Cần nhà xưởng, thiết bị và quy trình chạy ổn định. Làm ra rồi còn phải kiểm tra. Khay đạt đi tiếp, khay chưa đạt phải xử lý. Tiền đầu tư hôm nay chưa lập tức biến thành lô hàng tốt giao được ngày mai.',
'05-questioning,07-worried,14-point-up',[
('Vậy cứ','Người bấm nút nhưng khay chưa xuất hiện','button'),('Cần nhà xưởng','Thiết bị được lắp vào dây chuyền','build'),('Làm ra rồi','Cắt kiểm linh kiện thật','media-board'),('Khay đạt','Đầu dò chạm, khay tách hai nhánh','test'),('Tiền đầu tư','Lịch đổi, hàng tốt mới tới đầu ra','factory')])
add('customer','Khách chấp nhận mới giao',
'Còn khách hàng cũng cần đúng loại phù hợp với hệ thống của họ. Kỹ thuật viên lắp linh kiện, chạy kiểm tra, khách xác nhận rồi mới nhận hàng. Có công nghệ chưa có nghĩa giao được hàng ngay; sản phẩm còn phải phù hợp với khách.',
'07-worried,14-point-up,16-confident',[
('Còn khách hàng','Khách đưa yêu cầu vào bàn kiểm','spec'),('Kỹ thuật viên','Linh kiện vào khe, chạy thử','install'),('khách xác nhận','Dấu xác nhận và hàng sang tay','accept'),('Có công nghệ','Theo hàng từ xưởng tới khách','deliver')])
add('cycle','Khi lợi thế đổi chiều',
'Nếu nguồn cung tăng hoặc khách mua chậm lại, cán cân có thể đổi. Trong tình huống minh họa, cũng bốn người mua lúc nãy, giờ hàng đầy hơn mà ba đơn bị rút. Giá có thể chịu áp lực, phần lãi cũng vậy. Một quý thắng lớn không phải lời hứa cho mọi quý về sau.',
'07-worried,05-questioning,09-angry',[
('Nếu nguồn cung','Kho được bổ sung hàng','restock'),('Trong tình huống','Một dây chuyền khác hoàn thành lô','factory'),('cũng bốn người','Ba đơn rút, hàng nằm lại','withdraw'),('Giá có thể','Giá và ngăn lãi hạ xuống','cycle-drop')])
add('update','Cập nhật tới quý ba',
'Và câu chuyện đã đi tiếp. Công bố quý ba năm hai nghìn không trăm hai mươi sáu ghi lãi hoạt động một trăm lẻ bảy phẩy bốn nghìn tỷ won, tại trang năm tài liệu kết quả. Đó là kết quả đã công bố. Còn chuyện sau đó phải nhìn lại đơn hàng, giá bán và khả năng giao hàng, chứ không kéo thẳng một đường đi lên.',
'14-point-up,04-surprised,07-worried',[
('Và câu chuyện','Lịch quý1lật sang quý3','calendar'),('Công bố quý ba','Trang thật107,4 với khung số','evidence-latest'),('Đó là kết quả','Mốc kết quả dừng ở quý đã công bố','latest-result'),('Còn chuyện sau','Đơn, giá và khay hàng quay lại','levers')])
add('payoff','Mở đúng cánh cửa',
'Vậy vì sao ba tháng vượt cả một năm? Điện thoại là thứ mình thấy mỗi ngày, nhưng trong quý đang xét, mảng bán dẫn mới kéo phần lãi lớn nhất. Nhu cầu AI, nguồn cung chưa theo kịp, giá và sản phẩm giá trị cao cùng tạo lực đẩy. Lần sau đọc tin một hãng lãi lớn, bạn thử mở cánh cửa phía sau: họ thực sự đang bán thứ gì?',
'06-idea,16-confident,11-point-right',[
('Vậy vì sao','Quay lại quầy ban đầu, mở cửa sau','portal'),('Điện thoại là','Máy bán lẻ sang tay, sau cửa là khay chip','purchase'),('mảng bán dẫn','Chip kéo phần lớn thanh lợi nhuận','share'),('Nhu cầu AI','Ba hành động nối thành lực đẩy','payoff'),('Lần sau','Người mua nhìn lại thứ trong tay','shop')])
add('outro','Hẹn bạn tập sau',
'Bạn từng nghĩ điện thoại hay bộ nhớ mới là động cơ kiếm lãi của Samsung? Kể mình nghe ở bình luận nhé. Nếu thích cùng Cú Đèn mở những cánh cửa như vậy, bạn có thể đăng ký kênh. Nội dung mang tính chia sẻ góc nhìn, không phải lời khuyên đầu tư. Đèn mình vẫn để sáng ở đây. Hẹn bạn ở sự thật tiếp theo.',
'05-questioning,12-waving,12-waving',[
('Bạn từng nghĩ','Hai vật quay về bên Cú Đèn','host'),('Nếu thích','Cú mời xem tập tiếp, cửa sổ phố sáng','host'),('Nội dung','Giữ bối cảnh, lời ngắn trước kết','host'),('Đèn mình','Đèn sáng, câu kết trọn vẹn','end')])
