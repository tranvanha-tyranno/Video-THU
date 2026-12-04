"""Original Vietnamese narration and visual actions for the Samsung film."""
TITLE = 'Samsung kiếm tiền thế nào? Vì sao 3 tháng lãi hơn cả một năm?'
QUESTION = 'Điều gì khiến lãi hoạt động quý I/2026 vượt cả năm 2025?'
THESIS = 'Samsung Electronics bán thiết bị và linh kiện; cú nhảy đang xét chủ yếu ở bán dẫn, trong điều kiện bộ nhớ AI khan cung, giá và cơ cấu sản phẩm thuận lợi.'
SCENES = []
def add(chapter, kind, title, text, poses, actions, evidence=None):
    SCENES.append(dict(id=f's{len(SCENES)+1:02}', chapter=chapter, kind=kind, title=title, text=text, poses=poses.split(','), actions=actions.split('|'), evidence=evidence))

add(1,'hook','Ba tháng vượt một năm',
'Ba tháng đầu năm hai nghìn không trăm hai mươi sáu, Samsung Electronics báo lãi hoạt động năm mươi bảy phẩy hai nghìn tỷ won. Cả năm trước là bốn mươi ba phẩy sáu nghìn tỷ. Một quý đã vượt một năm. Bạn có thể đang nghĩ đến những chiếc điện thoại. Nhưng muốn hiểu khoản lãi này, mình cần mở cánh cửa phía sau quầy bán hàng.',
'04-surprised,05-questioning,14-point-up','Điện thoại được đặt lên quầy|Lịch quý hiện cạnh mốc năm|Mức quý vượt mốc năm|Cửa phía sau mở', 'compare')
add(1,'host','Cùng đi vào phía sau',
'Mình là Cú Đèn của Sự Thật Ẩn Giấu. Đây là thông tin được chúng tôi tổng hợp từ nhiều nguồn, chỗ nào chưa đúng bạn góp ý ở phần bình luận giúp mình nhé. Hôm nay, mình cùng bạn theo một chiếc điện thoại, đi từ cửa hàng đến linh kiện bên trong, rồi sang phòng máy phục vụ trí tuệ nhân tạo. Mình bắt đầu nhé.',
'12-waving,01-normal,11-point-right','Cú chào ngắn|Anh Lương nhận máy|Cửa hàng mở ra xưởng|Máy chủ hiện phía sau')
add(1,'scope','Đọc đúng khoản lãi',
'Trước hết, đây là Samsung Electronics trong báo cáo hợp nhất, không phải cộng tất cả công ty có chữ Samsung. Lãi hoạt động là phần còn lại sau chi phí kinh doanh được tính vào chỉ tiêu này, trước những khoản như chi phí tài chính và thuế thu nhập. Tiền thực thu lại là chuyện khác. Nội dung mang tính chia sẻ góc nhìn, không phải lời khuyên đầu tư.',
'01-normal,13-point-left,16-confident','Phạm vi một doanh nghiệp được giữ|Hàng bán đi, chi phí được tách|Phần lãi còn lại|Cú nhấn phạm vi')
add(2,'shop','Quầy hàng quen thuộc',
'Anh Lương bước vào cửa hàng, chọn điện thoại, thanh toán rồi mang máy về. Đó là con đường kiếm tiền dễ nhìn thấy nhất. Samsung còn bán ti vi, đồ gia dụng và những thiết bị khác. Nhưng giá bán của chiếc máy phải trang trải linh kiện, sản xuất, vận chuyển, bán hàng và nhiều chi phí nữa. Cửa hàng đông khách chưa cho mình biết phần lãi cuối cùng lớn bao nhiêu.',
'01-normal,11-point-right,05-questioning','Lương bước tới quầy|Nhân viên trao điện thoại|Lương thanh toán bằng thẻ|Các chi phí đi khỏi phần doanh thu')
add(2,'dialogue','Chiếc máy chỉ là mặt trước',
'Anh Lương hỏi: vậy cứ bán thêm điện thoại là lãi sẽ tăng thật mạnh à? Mình đáp: cần xem cả chi phí và thứ được bán nữa bạn nhé. Một chiếc máy cao cấp có thể mang lại kết quả khác chiếc máy giá thấp. Và phía sau quầy điện thoại còn có một cửa hàng lớn khác, nơi khách mua những linh kiện mà chúng ta ít khi nhìn thấy.',
'05-questioning,06-idea,11-point-right','Lương hỏi người dẫn|Nhân viên đặt hai loại máy|Camera theo linh kiện ra phía sau|Khách doanh nghiệp đến nhận hàng')
add(2,'components','Khách hàng ở phía sau',
'Ở phía linh kiện, khách hàng có thể là doanh nghiệp làm thiết bị hoặc hệ thống máy tính. Họ cần bộ nhớ, màn hình hay các thành phần bán dẫn phù hợp. Samsung cũng có hoạt động thiết kế chip và gia công chip theo đơn hàng. Hãy hình dung quầy phía trước bán món hoàn chỉnh, còn phía sau cung cấp những bộ phận để nhiều món khác có thể hoạt động.',
'13-point-left,11-point-right,01-normal','Đơn đặt hàng đến xưởng|Bộ nhớ và màn hình được chọn|Kỹ thuật viên kiểm linh kiện|Lô hàng được bàn giao')
add(2,'portfolio','Nhiều quầy, nhiều khách',
'Trong bức tranh ấy còn có màn hình và Harman, với sản phẩm âm thanh, giải pháp liên quan đến ô tô. Mình chỉ cần nhớ hai kiểu khách: người mua thiết bị để sử dụng, và doanh nghiệp mua bộ phận hoặc giải pháp để đưa vào sản phẩm của họ. Những con đường này cùng tồn tại. Nhưng mỗi quý, phần đóng góp lợi nhuận có thể khác nhau rất xa.',
'01-normal,13-point-left,11-point-right','Người mua đem thiết bị về|Doanh nghiệp nhận màn hình|Giải pháp âm thanh tới xe minh họa|Hai luồng khách tách rõ')
add(3,'evidence','Động cơ trong báo cáo',
'Vậy ở quý đầu năm hai nghìn không trăm hai mươi sáu, động cơ nào đang kéo mạnh? Trong tài liệu kết quả quý một của Samsung, trang sáu của tệp, mảng bán dẫn, gọi tắt là DS, báo lãi hoạt động năm mươi ba phẩy bảy nghìn tỷ won. Đặt cạnh mức năm mươi bảy phẩy hai của toàn công ty, bạn sẽ thấy sức nặng của phía linh kiện.',
'05-questioning,14-point-up,10-amazed','Trang nguồn được mở|Khung ô DS được vẽ|Cú chỉ vào cột đúng kỳ|Đối chiếu DS với toàn công ty','segments')
add(3,'evidence','Điện thoại vẫn có vai trò',
'Ở trang mười của cùng tài liệu, nhóm điện thoại và mạng viễn thông ghi nhận hai phẩy tám nghìn tỷ won lãi hoạt động. Đây là số gộp của hai hoạt động, mình không gán tất cả cho điện thoại. Quầy máy vẫn quan trọng. Nhưng trong quý đang xét, chỉ nhìn vào điện thoại sẽ bỏ lỡ phần lớn câu trả lời. Mình cần đi sâu thêm vào xưởng linh kiện.',
'13-point-left,01-normal,11-point-right','Khung chuyển sang dòng MX và Networks|Người mua vẫn nhận máy|Camera quay lại xưởng|Chip được chuyển tới bàn kiểm','segments')
add(3,'boundaries','Bán dẫn gồm nhiều việc',
'Có một chỗ rất dễ nhầm: DS là cả mảng bán dẫn, gồm bộ nhớ và các hoạt động khác. Con số của DS không phải lợi nhuận riêng của một loại chip. Samsung cho biết bộ nhớ lập kết quả kỷ lục, nhờ nhu cầu sản phẩm giá trị cao và giá bán thuận lợi. Đó là hướng giải thích mình sẽ theo, không biến một dòng lợi nhuận của cả mảng thành lợi nhuận riêng của HBM.',
'05-questioning,14-point-up,16-confident','Xưởng chia thành hoạt động cụ thể|Cụm bộ nhớ được chọn|Những hoạt động khác vẫn còn|Cú giới hạn kết luận')
add(3,'source-compare','Đúng kỳ, đúng thước đo',
'Hai số ở đầu bài cũng cần cùng một thước đo. Tài liệu kết quả cả năm hai nghìn không trăm hai mươi lăm, trang năm của tệp, ghi bốn mươi ba phẩy sáu nghìn tỷ won lãi hoạt động. Tài liệu quý một năm sau, trang năm, ghi năm mươi bảy phẩy hai. Mình đang so một quý với cả năm trước. Đây không phải mức tăng trưởng so với cùng quý năm trước.',
'13-point-left,11-point-right,16-confident','Mở nguồn năm trước|Khoanh ô cả năm|Chuyển sang đúng ô quý một|Cùng thước đo giữ nguyên','compare')
add(4,'server-real','Từ chiếc máy sang phòng máy',
'Bây giờ, thử rời cửa hàng và nhìn vào một trung tâm dữ liệu nói chung. Phía sau những dịch vụ trực tuyến là máy chủ, kết nối và hệ thống điện, làm mát. Khi người dùng yêu cầu một hệ thống trí tuệ nhân tạo xử lý công việc, bộ xử lý cần dữ liệu để làm việc. Khả năng tính toán rất mạnh vẫn cần được cấp dữ liệu phù hợp. Đây là chỗ bộ nhớ trở nên đáng chú ý.',
'11-point-right,01-normal,06-idea','Footage phòng máy minh họa|Người vận hành thao tác|Tác vụ gửi tới hệ thống|Cắt cận mô hình bộ nhớ')
add(4,'memory','Bàn làm việc của bộ xử lý',
'Bạn hình dung bộ xử lý như người đang làm việc, còn bộ nhớ là nơi đặt thông tin cần dùng ngay. Nếu thông tin đến chậm, người làm có lúc phải chờ. Trên mô hình đơn giản này, mình cho một tác vụ đứng lại khi thiếu dữ liệu, rồi tiếp tục khi dữ liệu tới. Hình giúp hiểu quan hệ, không phải mô phỏng tốc độ thật của một con chip cụ thể.',
'05-questioning,13-point-left,06-idea','Nhân vật xử lý nhận tác vụ|Dữ liệu đi qua đường hẹp|Nhân vật chờ dữ liệu|Tác vụ hoàn tất khi dữ liệu tới')
add(4,'bandwidth','Cần cả đường vận chuyển',
'Vì thế, thêm chỗ chứa chưa giải quyết mọi việc. Hệ thống còn cần đưa dữ liệu đến bộ xử lý đủ nhanh. Với một số ứng dụng hiệu năng cao, bộ nhớ băng thông cao, hay HBM, được thiết kế để phục vụ nhu cầu ấy. Mình giữ nguyên tác vụ, mở rộng đường dữ liệu trên hình để bạn thấy ý nghĩa của băng thông. Đường rộng hơn ở đây là cách diễn giải, không phải tỷ lệ kỹ thuật.',
'14-point-up,06-idea,16-confident','Giữ tác vụ và lượng dữ liệu|Mở thêm đường truyền|Dữ liệu tới đều hơn|Bộ xử lý tiếp tục công việc')
add(4,'hbm','Xếp lớp để kết nối',
'HBM dùng nhiều lớp bộ nhớ xếp chồng và kết nối với nhau, được tích hợp gần bộ xử lý trong những cấu hình phù hợp. Nó giúp đáp ứng nhu cầu di chuyển dữ liệu lớn. Nhưng sản phẩm thực tế còn phụ thuộc thiết kế, đóng gói và yêu cầu của khách hàng. Mình sẽ không biến hình xếp chồng này thành khẳng định rằng cứ xếp nhiều lớp là tự nhiên làm ra một sản phẩm tốt.',
'01-normal,14-point-up,16-confident','Từng lớp được hạ vào đúng vị trí|Các kết nối xuyên lớp hiện ra|Cụm bộ nhớ đặt cạnh bộ xử lý|Dữ liệu chuyển giữa hai khối')
add(4,'storage','Bộ nhớ và kho lưu trữ',
'Bên cạnh nơi làm việc còn có chỗ lưu dữ liệu lâu dài. Trong cách ví von của mình, đó là bàn làm việc và kho hồ sơ. DRAM phục vụ bộ nhớ làm việc; NAND được dùng cho lưu trữ, như trong ổ SSD. Các trung tâm dữ liệu cần nhiều loại sản phẩm với vai trò khác nhau. Vì vậy, câu chuyện hưởng lợi từ nhu cầu máy chủ rộng hơn một tên chip duy nhất.',
'13-point-left,11-point-right,06-idea','Dữ liệu cần dùng được đặt lên bàn|Hồ sơ được cất vào kho|Kỹ thuật viên lắp bộ nhớ|Nhân vật lắp thêm ổ lưu trữ')
add(4,'demand','Đơn hàng tới cùng lúc',
'Trong công bố kết quả quý một, Samsung mô tả nhu cầu bộ nhớ phục vụ trí tuệ nhân tạo và giá bán tăng trong điều kiện nguồn cung hạn chế. Hãy theo những đơn đặt hàng trên hình: khi khách muốn mua thêm mà hàng phù hợp chưa tăng kịp, áp lực lên nguồn cung xuất hiện. Đây là mô hình quan hệ cung cầu. Các đơn trên hình không đại diện hợp đồng hay khách hàng cụ thể nào.',
'01-normal,05-questioning,14-point-up','Các khách doanh nghiệp đặt hàng|Khay hàng hữu hạn được lấy đi|Một đơn phải chờ lô sau|Giá và lựa chọn sản phẩm đổi')
add(5,'dialogue','Giá tăng thì lãi tăng bao nhiêu?',
'Anh Lương lại hỏi: vậy giá bán tăng một chút thì phần lãi cũng chỉ tăng một chút thôi chứ? Mình lấy một ví dụ để bạn tự nhìn thấy. Đây là số giả định, không phải giá chip hoặc chi phí của Samsung. Giả sử một lô hàng bán được một trăm đơn vị tiền, tổng chi phí là tám mươi. Sau khi trừ chi phí, phần còn lại là hai mươi.',
'05-questioning,06-idea,13-point-left','Lương đặt câu hỏi|Một lô hàng được giao|Doanh thu 100 đi vào mô hình|Chi phí 80 tách ra, còn 20')
add(5,'margin','Giữ lượng, thay giá',
'Bây giờ vẫn lô hàng đó, lượng bán không đổi. Giả sử giá thuận lợi hơn, doanh thu lên một trăm hai mươi, còn chi phí trong ví dụ vẫn là tám mươi. Phần còn lại thành bốn mươi. Doanh thu thêm hai mươi phần trăm, nhưng phần lãi trong phép tính này tăng gấp đôi. Đó là lý do một thay đổi ở giá có thể tạo thay đổi lớn hơn nhiều ở phần còn lại.',
'14-point-up,10-amazed,16-confident','Giữ nguyên khay hàng|Doanh thu tăng từ100 lên120|Chi phí80 giữ nguyên|Lãi20 mở thành40')
add(5,'cost-change','Điều kiện của phép tính',
'Chị Tằn nhìn vào sổ và hỏi: nếu tiền điện, vật liệu hay công làm cũng tăng thì sao? Đúng rồi, lúc ấy phần chi phí phải thay đổi theo. Mình nâng chi phí trên cùng mô hình, phần lãi co lại ngay. Phép tính vừa rồi chỉ tách tác động của giá. Để giải thích Samsung thật, mình phải quay về sản lượng, giá bán, cơ cấu sản phẩm và chi phí thực trong báo cáo.',
'05-questioning,07-worried,16-confident','Chị Tằn đưa sổ chi phí|Một chi phí tăng đi vào mô hình|Phần lãi thu hẹp|Cú trở về dữ kiện doanh nghiệp')
add(5,'mix','Bán thứ gì cũng quan trọng',
'Còn một nút nữa là cơ cấu sản phẩm. Một xưởng có thể phục vụ các nhu cầu khác nhau. Khi có khả năng bán nhiều sản phẩm giá trị cao hơn, kết quả không chỉ do bán thêm bao nhiêu chiếc. Tuy vậy, sản phẩm phức tạp cũng có yêu cầu và chi phí riêng. Cần giao được hàng phù hợp và được khách chấp nhận; một danh sách công nghệ mới chưa tự biến thành lợi nhuận.',
'06-idea,11-point-right,16-confident','Khách gửi hai nhu cầu khác nhau|Xưởng phân luồng đơn|Kiểm tra sản phẩm theo yêu cầu|Khách nhận lô đạt yêu cầu')
add(6,'factory','Vì sao không làm thêm ngay?',
'Nghe đến hàng khan và giá cao, bạn có thể hỏi: sao không mở máy làm thật nhiều? Trong sản xuất bán dẫn, tăng năng lực không giống bật thêm một chiếc bếp. Nhà xưởng, thiết bị, con người và quy trình phải cùng đáp ứng. Một kế hoạch đầu tư cần thời gian trước khi thành những lô hàng có thể giao. Cánh cửa xưởng phía sau quầy vì thế không mở rộng chỉ bằng một cái bấm nút.',
'05-questioning,15-shrugging,11-point-right','Kỹ thuật viên nhận đơn thêm|Máy đang xử lý đủ khay|Đội mở rộng chuẩn bị thiết bị|Khách chờ sản phẩm thực')
add(6,'yield','Làm ra rồi còn phải đạt',
'Làm ra một tấm bán dẫn cũng chưa kết thúc công việc. Sản phẩm phải được kiểm tra và đi qua những công đoạn phù hợp trước khi dùng được. Trên mô hình, khay đạt yêu cầu đi tiếp, khay chưa đạt được tách riêng. Mình không gắn tỷ lệ lỗi tưởng tượng cho Samsung. Điều cần hiểu là năng lực danh nghĩa và số sản phẩm tốt giao được có thể là hai câu chuyện khác nhau.',
'01-normal,13-point-left,14-point-up','Tấm bán dẫn tới bàn kiểm|Đầu kiểm tra chạm đúng vị trí|Khay đạt được chuyển tiếp|Khay chưa đạt đi nhánh riêng')
add(6,'qualification','Khách cần đúng sản phẩm',
'Khách hàng doanh nghiệp cũng không mua mọi bộ nhớ chỉ vì có sẵn hàng. Sản phẩm phải hợp hệ thống của họ, đáp ứng yêu cầu và được kiểm chứng. Kỹ thuật viên trong cảnh minh họa lắp linh kiện, chạy kiểm tra rồi mới xác nhận. Vì thế, có công nghệ, có năng lực sản xuất và có đơn hàng giao thành công là các mắt xích nối nhau. Bỏ qua một mắt xích sẽ làm câu chuyện trở nên quá dễ.',
'05-questioning,11-point-right,16-confident','Kỹ thuật viên nhận linh kiện|Lắp vào hệ thống thử|Tác vụ kiểm tra chạy|Khách xác nhận và nhận hàng')
add(6,'two-sides','Một giá, hai phía',
'Bây giờ quay lại quầy điện thoại. Giá bộ nhớ thuận lợi cho người bán linh kiện, nhưng có thể tạo áp lực cho bên làm thiết bị cần mua linh kiện. Với một doanh nghiệp có nhiều hoạt động, các phía không nhất thiết cùng vui như nhau. Mình không cộng đơn giản mọi giao dịch giữa những quầy nội bộ thành doanh thu mới. Báo cáo hợp nhất phải xử lý các giao dịch nội bộ ấy.',
'13-point-left,11-point-right,05-questioning','Xưởng giao linh kiện|Quầy thiết bị nhận hóa đơn minh họa|Hai phía có phản ứng khác nhau|Giao dịch nội bộ được tách khỏi khách ngoài')
add(7,'cycle','Thuận lợi có kéo dài mãi?',
'Đến đây, câu hỏi hay hơn là điều kiện nào có thể thay đổi. Nếu năng lực cung ứng tăng, nhu cầu chậm lại hoặc cạnh tranh mạnh hơn, giá và phần lãi có thể chịu áp lực. Trên mô hình quen thuộc, mình cho thêm hàng xuất hiện trong khi đơn mua ít đi. Lợi thế khan cung giảm. Một quý rất tốt cho biết chuyện đã xảy ra; nó không tự bảo đảm những quý sau giống hệt.',
'05-questioning,07-worried,16-confident','Khay hàng được bổ sung|Một số khách giảm đơn|Hàng tồn ở lại|Giá và lãi thu hẹp trên mô hình')
add(7,'risk','Đọc cả phần phải bỏ ra',
'Ngoài giá bán còn có số tiền và công sức cần bỏ ra để giữ năng lực cạnh tranh. Thiết bị, nghiên cứu, vận hành và sản phẩm mới đều cần nguồn lực. Khi đọc một doanh nghiệp, mình muốn nhìn cả kết quả lẫn những điều kiện tạo ra nó. Lãi hoạt động, dòng tiền và đầu tư là những góc khác nhau. Nhìn một con số lớn rồi gọi tất cả là tiền có thể tiêu ngay sẽ dễ hiểu sai.',
'01-normal,13-point-left,16-confident','Đầu tư đưa thiết bị tới xưởng|Người nghiên cứu thử sản phẩm|Đơn hàng tạo kết quả kinh doanh|Lịch thu tiền được đặt riêng')
add(7,'update','Cập nhật đúng thời điểm',
'Mình cũng cập nhật để bạn không nhầm quý một là kết quả mới nhất. Trong công bố quý ba năm hai nghìn không trăm hai mươi sáu, Samsung ghi nhận một trăm lẻ bảy phẩy bốn nghìn tỷ won lãi hoạt động. Báo cáo kết quả quý ba, trang năm của tệp, cho thấy con số ấy. Đây là diễn biến tiếp theo đã công bố, không phải dự báo mà mình suy từ phép tính giả định.',
'14-point-up,10-amazed,16-confident','Lịch chuyển sang quý ba|Trang báo cáo đúng kỳ mở|Khoanh ô107,4|Cú phân biệt kết quả với dự báo','latest')
add(8,'application','Mang cách đọc về bên mình',
'Với người xem ở Việt Nam, bài học có thể dùng ngay là nhìn một thương hiệu qua nhiều lớp. Khi đọc tin một công ty lãi lớn, bạn thử hỏi: họ thực sự bán gì, mảng nào đóng góp, rồi giá bán và chi phí đã đổi ra sao? Một thương hiệu quen ngoài cửa hàng có thể chỉ cho mình thấy một phần hoạt động. Cánh cửa phía sau mới giải thích vì sao kết quả đổi mạnh.',
'06-idea,13-point-left,11-point-right','Lương đọc tin trên máy|Theo sản phẩm về nguồn thu|Chị Tằn so chi phí|Cánh cửa xưởng mở lại')
add(8,'payoff','Trả lời câu mở',
'Vậy vì sao ba tháng vượt một năm? Một, Samsung Electronics có cả thiết bị và linh kiện. Hai, quý đang xét cho thấy sức nặng rất lớn của mảng bán dẫn, với bộ nhớ là động lực được công ty nêu. Ba, nhu cầu, nguồn cung, giá và cơ cấu sản phẩm có thể làm phần lãi thay đổi nhanh. Mình đã đi từ quầy điện thoại tới xưởng phía sau để tìm đúng động cơ ấy.',
'16-confident,13-point-left,11-point-right','Quầy thiết bị hoạt động|Xưởng giao linh kiện|Ba mắt xích được nối bằng hành động|Trở lại chiếc điện thoại đầu bài')
add(8,'outro','Hẹn ở sự thật tiếp theo',
'Trong quý đang xét, bạn từng nghĩ Samsung kiếm khoản lãi lớn nhất từ điện thoại, hay đã nghĩ đến bộ nhớ? Kể mình nghe ở phần bình luận nhé. Nếu muốn cùng Cú Đèn mở thêm những cánh cửa phía sau các thương hiệu quen thuộc, bạn có thể đăng ký kênh. Đèn mình vẫn để sáng ở đây. Hẹn bạn ở sự thật tiếp theo.',
'05-questioning,02-happy,12-waving','Lương và Tằn quay lại cửa hàng|Cú hướng về người xem|Đèn được đưa lên nhẹ|Cú vẫy chào, giữ hình tới hết lời')

# Remove two supplementary repetitions after native-duration measurement; retain all original takes.
SCENES = [s for s in SCENES if s["id"] not in {"s07", "s27"}]
