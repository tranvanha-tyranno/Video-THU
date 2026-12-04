"""Editorial layout-state catalog reviewed against all550 one-Hz source samples."""
import json
from relearn_ova6_motion import OUT,OLD,save
# Boundaries are nominal visual observations, NOT asserted frame-accurate cut points.
STATES=[
(0,'host','Cú giới thiệu','Phố đêm, trăng, bảng; cú là chủ thể; biểu cảm thay trạng thái.'),
(3,'scene','Trại1975','Nhóm người, lều, địa hình; thiết lập nơi và người trước số liệu.'),
(12,'data','Tỷ lệ và quy mô','Pie và chồng tiền/tiền rơi; số bổ sung theo lời, không chứng minh nguồn số.'),
(20,'real','Tay làm móng','Hành động nghề chiếm cả khung; nối danh từ nail thành việc thật.'),
(25,'diagram','Hai câu hỏi','Chai sơn làm vật neo, lần lượt thêm câu hỏi nguồn gốc và hiện tại.'),
(32,'host','Sổ tay','Cú dẫn, không gian đêm; định vị câu chuyện.'),
(34,'host','Phạm vi','Giữ cảnh cú, thay chữ về nguồn/phạm vi; không dùng intro thương hiệu dài cho phim mới.'),
(44,'real','Máy bay','Chuyển động cất cánh thật; cảnh minh họa hiện đại, không xác thực1975.'),
(48,'scene','Trại và người','Quay lại trại đã thiết lập, hai nhân vật cụ thể.'),
(54,'diagram','Tippi','Silhouette và thông tin; held composition, không phải rig hoạt hình phức tạp.'),
(67,'diagram','Ba nghề','Đánh máy→may→móng, từng icon xuất hiện, nghề cuối được nhấn vàng.'),
(74,'real','Chăm sóc móng','Cận thao tác bàn tay, dụng cụ, lớp sơn; hiện vật thay khái niệm.'),
(81,'scene','Dạy nghề','Nhân vật và bàn trong salon; hành động dạy đặt trong bối cảnh.'),
(84,'diagram','Dusty','Silhouette/tên, rồi20người; không gọi là chân dung chính xác.'),
(93,'diagram','Học–giấy phép–việc','Danh sách xuất hiện theo ba bước của lời.'),
(101,'data','20–20–20','Ba cột lần lượt xuất hiện; cùng mốc bằng nhau tạo payoff.'),
(105,'host','Hạt giống','Nền ba số làm mờ, cú được đưa lên lớp trước để chốt.'),
(108,'diagram','Dễ bắt đầu','Chai sơn neo một bên; điều kiện thêm dần, không mọi thứ hiện ngay.'),
(124,'diagram','Mạng người','Một người→ba nhánh→hàng người; neo người đầu và nối quan hệ qua lời.'),
(137,'host','Tên cơ chế','Đổi sang lưới xanh để đặt tên vốn xã hội; cú giải thích sau ví dụ.'),
(143,'scene','Chọn nghề trên phố','Một nhân vật trước các cửa hàng; câu hỏi được gắn vào thế giới cụ thể.'),
(153,'real','Từ nghề đến cộng đồng','Bàn tay trong không gian salon; không dùng footage ngân hàng chung.'),
(157,'host','Cú nối ý','Giữ nền salon, làm mờ nền; cú và câu chốt rõ hơn.'),
(164,'scene','Salon cũ','Nội thất, gương/ghế, khách; bổ sung đặt lịch/giá cao/ngồi lâu theo lời.'),
(175,'scene','Tiệm nhỏ nhanh rẻ','Trở lại phố, xe chạy qua, khái niệm mới gắn cùng loại thế giới.'),
(177,'real','Khu mua sắm','Aerial thực cho thấy vị trí và lưu lượng; không chứng minh kinh tế từ bản thân cảnh.'),
(184,'host','Giá rẻ có lỗ?','Giữ khu mua sắm mờ phía sau và cho cú hỏi; không wipe bỏ mọi neo.'),
(188,'real','Mâm cơm','Một clip thao tác bày món; nhãn giá/khách là giả định so sánh.'),
(193,'real','Cơm bình dân','Clip món khác tương ứng mô hình giá khác; quan sát hành động trước tính toán.'),
(198,'data','Tính doanh thu','Hai cột cùng gốc, giá×khách→tổng; ghi minh họa; hình tiền trong mẫu không phải lúc nào khớp chữ.'),
(203,'real','Khách quay lại','Trở về tay làm móng, nối kết quả tính với hoạt động nghề.'),
(207,'diagram','Trước–sau tần suất','Một lịch trước, sau đó thêm lịch sau và mũi tên; trạng thái so sánh rõ.'),
(211,'real','Khách đa dạng','Cảnh khách/thợ trong salon, chủ thể là người đang dùng dịch vụ.'),
(217,'scene','Thị trường lớn','Phố và nhóm người; thế giới mở rộng thay vì chỉ chữ tăng trưởng.'),
(221,'diagram','Cần gì mở tiệm','Cửa hàng neo trái; từng điều kiện được thêm, danh sách có vai trò ở đoạn này.'),
(232,'real','Hệ sinh thái sẵn','Người xử lý/thao tác hàng trong không gian thật; clip không tự chứng minh ngôn ngữ.'),
(236,'diagram','Hệ sinh thái','Cửa hàng ở giữa; trường, phân phối, báo, môi giới nối từng lượt.'),
(251,'host','Gọi người quen','Giữ sơ đồ mờ; cú chốt cơ chế giảm chi phí tìm kiếm.'),
(256,'real-held','Làng nghề','Ảnh thật/khung giữ về gốm; không đủ bằng chứng gọi footage chuyển động.'),
(261,'diagram','Chuỗi gốm','Bình gốm và các vai trò thêm dần; ví dụ quen dẫn tới cơ chế cụm ngành.'),
(270,'data','Làng nghề50bang','Mạng điểm mở ra trên vùng bao; cách biểu đạt phạm vi, không là bản đồ địa lý chính xác.'),
(275,'host','Lớn cỡ nào?','Mạng điểm mờ, cú hỏi trước phần quy mô.'),
(277,'data','Tỷ lệ','Pie giữ bên trái, tỷ lệ địa phương bổ sung bên phải; giữ phạm vi từng số.'),
(287,'data','Hai ước lượng','Một cột tiền rồi cột so sánh; không coi hai thống kê khác phạm vi là trực tiếp đồng nhất.'),
(300,'diagram','Vì sao chênh','Ba nguyên nhân thêm theo lời; sơ đồ giải giới hạn dữ liệu.'),
(311,'data','Cơ cấu lao động','Hai tỷ lệ xuất hiện theo thứ tự; không nhiều chữ thuyết minh quanh số.'),
(319,'host','Nhưng','Cú trước hai số mờ chuẩn bị đảo chiều; biểu cảm đóng vai trò ngắt nhịp.'),
(325,'data','Thu nhập thấp','Một tỷ lệ lớn, sau đó số đối chiếu; payoff vào điểm bất ngờ.'),
(331,'diagram','Lợi thế thành áp lực','Mũi tên từ dễ vào nghề; đưa cơ chế ngược lại vào phần sau.'),
(338,'scene','Phố cạnh tranh','Cùng phố; tiệm thứ2/3/4 và người chủ thêm vào, không đổi không gian vô cớ.'),
(353,'data','Tiệm và khách','×4tiệm, số khách không×4; so hai đại lượng cùng khung.'),
(358,'scene','Giảm giá','Trở lại phố; giá/biển ưu đãi thay đổi trên chính cửa hàng.'),
(366,'diagram','Chi phí còn','Thuê/điện/đồ nghề/lương thêm theo lời; không thể suy lợi nhuận chỉ từ doanh thu.'),
(376,'diagram','Giới hạn lao động','Bàn tay và giờ xuất hiện: biến giới hạn thời gian thành vật cụ thể.'),
(379,'data','Đua xuống đáy','Đồ thị dốc xuống, cú phản ứng; đường là hình giải thích, không chuỗi dữ liệu kiểm chứng.'),
(387,'real','Báo chí','Máy in thật làm hình bối cảnh báo; không là tài liệu gốc của điều tra.'),
(396,'scene','Kiểm tra','Bàn làm việc và giấy; môi trường minh họa của câu chuyện.'),
(401,'diagram','Cân hai phía','Một cân, hai vế; trục quay là cách mã hóa sự cân nhắc, không số đo pháp lý.'),
(408,'diagram','Ai chịu','Giữ cân, bổ sung hệ quả người làm chịu áp lực; cảnh phát triển bằng ý mới.'),
(413,'real','Tiền và gia đình','Tay đếmUSD, phù hợp câu đang nói tới Mỹ; không áp vào sốVND của phim mới.'),
(417,'diagram','Tiền trong cộng đồng','Ba người/nghề, mũi tên nối vòng theo lời; giữ tác nhân thay vì điểm vô danh.'),
(422,'real','Địa bàn Mỹ','Cảnh phố/cây cọ; chỉ là bối cảnh nếu chưa xác minh địa điểm.'),
(428,'real','Về quê','Đường phố Việt Nam làm điểm nối địa lý.'),
(431,'data','Kiều hối','Hai đầu địa lý+tiền+mũi tên; hướng hình trong mẫu cần kiểm, không sao chép lỗi.'),
(437,'diagram','Trở về bàn tay','Bàn tay là callback chủ đề nghề, hạ quy mô số về người.'),
(445,'real','Đóng cửa2020','Biển đóng cửa quay thật; cắt tới một vật mang thay đổi điều kiện.'),
(451,'host','Chuyển thời kỳ','Không gian đêm ngắn làm cầu nối.'),
(452,'scene','Phố đóng cửa','Giữ phố, đổi biển đóng cửa/cho thuê; nghĩa vụ thuê tiếp tục.'),
(456,'diagram','Sản phẩm thay thế','Bộ móng dán rồi đồng hồ; lợi ích mới nhìn được bằng vật và thời gian.'),
(464,'scene','Đổi cạnh tranh','Trở lại salon và hai nhân vật; cạnh tranh bằng trải nghiệm.'),
(467,'real','Trải nghiệm','Cảnh chăm sóc thật cho thấy dịch vụ, không chỉ chữ trải nghiệm.'),
(472,'real','Sẵn lòng trả','Cảnh tay làm móng tiếp nối chủ thể; không coi clip chứng minh mức giá.'),
(478,'host','Lý do quay lại','Nền thao tác thật mờ, cú chốt lý do trả tiền.'),
(483,'scene','Liên hệ Việt Nam','Dãy hàng quán thay đổi nội dung bảng hiệu; không gian lặp giúp khái quát.'),
(492,'scene','Sang nhượng','Đổi một bảng hiệu ở cùng dãy phố, cho thấy hệ quả có nơi chốn.'),
(494,'host','Ba câu hỏi','Cú và nhân vật người nghe, nêu công cụ tự xét.'),
(499,'diagram','Câu hỏi tăng dần','Ba dòng thêm ở các mốc khác nhau; giữ phần đã hỏi để liên kết.'),
(524,'data','Một cái nghề','Thesis cuối trên lưới xanh, không chèn thêm chủ đề.'),
(529,'scene','Callback trại','Quay về đúng nhóm người/lều khởi đầu; ý nghĩa được khép vòng.'),
(539,'host','CTA','Đăng ký/bình luận/kết; giữ đủ câu cuối, không kéo đuôi vô cớ.'),
]
def main():
 duration=16513/30;rows=[]
 for i,(start,kind,title,note) in enumerate(STATES):
  end=STATES[i+1][0] if i+1<len(STATES) else duration
  rows.append(dict(id=i+1,start=start,end=end,kind=kind,title=title,observation=note,boundaryMethod='nominal one-Hz reviewed layout-state boundary; refine with transition strips, not claimed exact cut'))
 save('scene-catalog.json',rows)
 counts={k:sum(r['end']-r['start'] for r in rows if r['kind']==k) for k in sorted({r['kind'] for r in rows})}
 save('catalog-coverage.json',dict(states=len(rows),durationSeconds=duration,nominalStateSeconds=counts,warning='Visual role taxonomy, approximate one-Hz boundaries. Real-world visual is not automatically verified live footage/source authenticity; host can overlay either real or coded imagery. No quota for future videos.'))
 lines=['# OVA6 — toàn bộ trạng thái bố cục đã đối chiếu','', 'Mốc dưới là ranh giới danh nghĩa theo550mẫu1Hz, không phải cutlist chính xác tới frame. Phân tích chuyển động chi tiết và trace30fps lưu riêng. Không gọi mô hình/số liệu nguồn là thông tin đã kiểm chứng.','', '| Khoảng | Loại | Hình và sự phát triển |','|---|---|---|']
 for r in rows:lines.append(f"|{r['start']:.0f}–{r['end']:.2f}s|{r['kind']}|**{r['title']}** — {r['observation']}|")
 (OUT/'SCENE-BY-SCENE.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 print('CATALOG',len(rows),counts,flush=True)
if __name__=='__main__':main()
