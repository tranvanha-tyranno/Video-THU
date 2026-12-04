# Bài học áp dụng — đối chiếu từng unit Vingroup nâng cấp

23/11/2026. **r01 REJECTED: thiếu hình thực tế, prose yếu.** Review lời hoặc technical pass cũ không đảo phản hồi đó. Bảng dưới ghi điều nhìn thấy trong **script**, không chứng nhận hình, take hoặc bản phim mới đã được duyệt.

Đã đọc toàn bộ `workflows/reference-video/vingroup_upgrade_content.py`: **29 unit, 1.848 đơn vị cách trắng** gần tương ứng âm tiết Việt. Các ID nhảy `u15`, `u27`; không tự coi đó là đoạn bị thiếu vì danh sách hiện tại không chứa hai ID này. SHA-256 bản đối chiếu: `690b8ef6e9726a41b33d849fad3b8224ac3fa3558c7d1a4f5fcd201d338b3780`.

Đã đọc `OVA_PROJECT_PROMPT.md`, SHA-256 `d464735f247d7e5a0223ffd7197b2d4abc7a8750a741d58d970a9910ba3f74a7`. Nguồn kỹ thuật và mốc tham chiếu tại [README](README.md) cùng ba báo cáo liên kết ở đó. Lượt này không kiểm lại toàn transcript chín mẫu, không kiểm toàn bộ số mới với báo cáo gốc, không xem/nghe bản nâng cấp.

## Khóa tham chiếu kỹ thuật

- **L-BF:** [Lóng buffet](https://www.youtube.com/watch?v=kOAFJKXNt2g), 02:35–03:15 tích lũy phép tính; 03:27–03:43 hỏi điều chưa giải; 10:53–11:10 nêu điều kiện làm mô hình đổi nghĩa.
- **L-TCG:** [Lóng TCG](https://www.youtube.com/watch?v=gNznfzAUiLw), 09:39 hỏi nghịch lý còn lại; 10:50–11:05 soi cùng một vật theo nhiều tiêu chí.
- **L-N:** [Lóng Nail](https://www.youtube.com/watch?v=hHKah11CH_c), 03:12–03:22 nối mạng lưới sang khách hàng; 09:00–09:25 trạng thái cùng phố thay đổi.
- **BG-M:** [Bò và Gấu Mixue](https://www.youtube.com/watch?v=jWzvu5iFUVQ), 02:52–04:59 bộ máy sau tăng trưởng; 06:46–08:18 áp lực khi điều kiện đổi.
- **BG-GV:** [Bò và Gấu gia vị](https://www.youtube.com/watch?v=-lK9luofdtU), 00:31–02:38 thao tác/vật thể; 10:40–11:03 callback cùng không gian.
- **BG-MG:** [Bò và Gấu mì gói](https://www.youtube.com/watch?v=onE9lph5pzo), 00:33–01:14 phản biện và trục so sánh; 09:16–09:25 là lời nhắc tránh payoff yếu.
- **M-V:** [Mèo Vingroup](https://www.youtube.com/watch?v=ufOUOsshn1M), 02:37–11:10 hỏi → đọc dòng → kết luận nhỏ; 21:01–22:05 bán chịu → cần dòng tiền.
- **M-G:** [Mèo gym](https://www.youtube.com/watch?v=C88INzmoxik), 11:10–15:10 tiền nhận trước và nghĩa vụ tương lai; 17:30–cuối callback hệ quả.
- **M-K:** [Mèo kinh tế nhập môn](https://www.youtube.com/watch?v=ajSgPQMVSiw), 00:00–02:07 tình huống trước thuật ngữ; khoảng 08:00 callback giới hạn thời gian.

Các khóa chỉ sự tương đồng kỹ thuật, **không khẳng định quan hệ sao chép hoặc nguồn gốc độc quyền của thủ pháp**. Nội dung mới dùng số liệu/tình huống Vingroup và mô hình hai lịch riêng; không chuyển thẻ bài, buffet, thẻ gym, sản phẩm, câu đùa hay nhân vật kênh mẫu vào phim. Trùng đối tượng doanh nghiệp với M-V không cho phép bê suy đoán hay phép so sánh của họ; claim phải có nguồn sơ cấp riêng.

## Đối chiếu đủ 29 unit

Mọi hàng có trạng thái **đã thể hiện ở lời/brief hình trong script; chưa xác minh render trong tác vụ này**. Cột cuối là yêu cầu kiểm cụ thể trước khi gọi bài học đã áp dụng trọn vẹn.

| Unit | Kỹ thuật học và triển khai riêng đã có | Hình/căn cứ cần kiểm |
|---|---|---|
| **u01** | L-BF / M-V: con số có phạm vi → nghịch lý → câu hỏi; mở bằng chi phí lãi + phát hành 6T2025 rồi dẫn “hai lịch”. | `entity, construction` phải ra asset cụ thể; nhãn gần 76 là số bình quân lịch sử, không hóa đơn hiện tại. |
| **u02** | M-K / BG-GV: vật thấy được trước thuật ngữ; đô thị/nhà máy dẫn sang tài sản chưa chắc thành tiền đúng hẹn. | `entity, factory, money`: đúng đối tượng hoặc ghi minh họa; không gán ảnh cơ sở thành bằng chứng một khoản thiếu tiền. |
| **u03** | Phần scope riêng OVA; không nhập intro/mascot/sponsor của ba kênh. Giới thiệu Cú Đèn và giới hạn tài chính sau hook. | Canonical cú, nhận diện và lời giới thiệu theo prompt hiện hành; nghe take để kiểm nhịp, không suy từ chữ. |
| **u04** | L-TCG / M-V: định nghĩa phạm vi trước so sánh; hợp nhất, kỳ và soát xét được chốt trước số. | Trang bìa/tiêu đề đúng bản; không gán con số hợp nhất riêng VinFast. |
| **u05** | L-BF: dựng phép tính từng thành phần bằng dữ kiện Vingroup: dòng chi phí, 181 ngày, 75,8. | Dùng giá trị gốc 13.716,558 tỷ để tính; lời đọc tròn 13.717 không thay tử số chính xác. |
| **u06** | BG-MG / L-TCG: soi cùng tổng theo một tiêu chí; lãi vay và phát hành tách riêng, lãi riêng 69,9. | Bảng nguồn/cấu phần đúng; không vẽ tất cả 75,8 thành tiền lãi vay đã trả. |
| **u07** | M-K: nhu cầu hình dung lịch phát sinh trước giải thích bình quân. | Calendar thay đổi trạng thái; lịch minh họa không giả thành lịch hợp đồng Vingroup đã xác minh. |
| **u08** | M-V / L-BF: đổi thước đo vì câu hỏi mới “đã chuyển bao nhiêu”; tiền lãi trả bình quân 66,8. | Dòng tiền đã trả đúng kỳ/đơn vị; so sánh khác cả phạm vi và thời điểm, không ngụ ý chênh lệch đều do nợ lãi. |
| **u09** | M-K: một hành động trước thuật ngữ; tháng sáu ghi chi phí, tháng bảy trả. | Nhãn ví dụ; hiện được trạng thái sổ và tiền riêng. Không dùng nó làm đối chiếu hoàn chỉnh chênh lệch doanh nghiệp. |
| **u10** | BG-GV: đặt khoản mục vào vật thể; chi phí đi vay đi vào giá trị công trình đủ điều kiện, nêu 1.153 tỷ. | `construction, crane` chỉ bối cảnh; tài liệu mới chứng minh số/khoản vốn hóa. Không tự cộng với tiền đã trả. |
| **u11** | M-V: kết quả cuối bảng sinh câu hỏi về nguồn lợi nhuận; nói rõ không trừ lại lãi vay. | 4.539,802 tỷ là hợp nhất sau thuế. Chuyển từ ảnh tập đoàn về dòng nguồn; không trừ chi phí lần hai. |
| **u12** | L-TCG / M-V: phát hiện mới mở tầng giải thích; kết quả thuần âm đối chiếu lợi nhuận khác dương. | Chỉ tiêu thuần đã chứa thu/chi tài chính; không ghi thành EBIT, lỗ xe hoặc lỗ toàn tập đoàn. Nguồn sơ cấp cho số mới. |
| **u13** | M-V: đi từ câu hỏi tới thuyết minh thay cho phán đoán. Khoản tài trợ được gắn loại thu nhập cụ thể. | **Kiểm trọng yếu:** trang note 34, giá trị hơn 23.000 tỷ, chủ thể, điều khoản và “chủ yếu”. Không lấy Mèo làm nguồn; không biến thu nhập ghi nhận thành tiền đã nhận trong kỳ. |
| **u14** | L-BF / M-V: lời giải có giới hạn; nguồn lợi nhuận khác lịch nhận tiền, phải hỏi độ lặp lại. | `factory, customer` không được ám chỉ bán hàng tạo ra khoản tài trợ. Phân vai hình rõ, không tự dự báo nguồn hỗ trợ tương lai. |
| **u16** | BG-M / M-K: phản biện ngắn rồi giải ngay; nhân vật OVA hỏi có lãi vẫn thiếu tiền được không. | Chị Tằn là nhân vật hư cấu theo brief, không đại diện doanh nghiệp. Lời bán chịu là cơ chế, không cáo buộc trường hợp thật. |
| **u17** | M-V / L-BF: áp định nghĩa ngay vào số tiền kinh doanh thuần và chốt nó đã trừ lãi/thuế. | Mã 20 sau mã 14/15; số gốc 70.748,727 tỷ. Cầu tiền không trừ lãi/thuế thêm lần nữa. |
| **u18** | L-N / M-V: lật điều kiện của kết quả dương bằng biến động vốn lưu động. | Tăng phải trả hơn 65.000 tỷ không đồng nghĩa toàn bộ là nhà cung cấp chậm trả. Hình công trường không làm chứng cho điều đó. |
| **u19** | M-G: tiền hiện có đi cùng nghĩa vụ; triển khai bằng công trình/hóa đơn riêng thay thẻ gym. | Nhãn mô hình minh họa; có thay đổi nhận tiền → còn phải giao/trả. Không gán cơ cấu minh họa thành cơ cấu mọi khoản phải trả. |
| **u20** | L-N / L-BF: tiền kinh doanh chưa giải đủ đầu tư, từ đó cần hỏi huy động. | Dòng đầu tư **thuần** âm ~93.000 tỷ gồm nhiều hoạt động; `crane, factory` không biến nó thành tổng capex hay chi riêng nhà máy. |
| **u21** | L-BF: hai chiều tiền xây dần thành chênh ròng; 130.467 vào và 78.158 trả gốc → 52.309. | Giữ tên gốc vay, phân biệt lãi, không ghi chênh này là toàn bộ dòng tài chính; tính từ số chính xác. |
| **u22** | BG-M / L-N: cơ chế thuận lợi có nghĩa vụ/điều kiện đi kèm, hỏi sâu hơn thay kết tội. | `entity, crane, money`: không vẽ mũi tên truy đích khoản vay vào dự án hay trả lãi cụ thể khi nguồn chỉ là bảng tổng. |
| **u23** | L-BF / M-V: cộng các phần thành một phép nối kiểm được, chốt trước khi đi tiếp. | Nối 42.582,366 + 70.748,727 − 93.033,873 + 53.903,711 + 558,894 = 74.759,825 tỷ. Nhãn âm/dương đúng; lời tròn không thay giá trị tính. |
| **u24** | BG-MG / M-V: dùng cùng trục loại nghĩa vụ để giải một nhầm lẫn thay mở giáo trình. | Người mua trả trước/nhà cung cấp không cùng một nợ vay chịu lãi; dùng bảng/nhãn, không bịa lãi suất cho toàn bộ nợ. |
| **u25** | L-N / M-G: cùng đối tượng qua các trạng thái; công trình và hai lịch làm ẩn dụ xuyên bài. | Dịch lịch thu nhưng giữ lịch nghĩa vụ để thấy khoảng lệch. Không ghi một tiến độ chậm thực tế nếu chỉ có ảnh minh họa. |
| **u26** | BG-M / L-BF: phản biện rồi thử bằng điều kiện vốn đắt/khó hơn, tiền về chậm. | Câu hỏi hư cấu được trả bằng cơ chế có điều kiện; không gán lãi suất mới hoặc mất tiếp cận vốn cho Vingroup. |
| **u28** | M-V / L-TCG: giới hạn kỳ/nhãn và tình trạng báo cáo được giữ khi đưa hiện tại vào kết. | Bìa/trang quý III/2026 đúng; brief nói phải kiểm tình trạng soát xét, chưa phải xác nhận đã có hình/caption nêu rõ trạng thái. |
| **u29** | L-BF / M-G: callback trả hook bằng chuỗi nguồn–sử dụng và hai lịch, không chỉ lặp con số. | Recap có phát hiện về kinh doanh/đầu tư/tài chính; nguồn tổng chưa chỉ đồng tiền nào trả từng kỳ lãi. Không biến thành kết luận khỏe/yếu chắc chắn. |
| **u30** | M-K / BG-MG: công cụ áp dụng sau đáp án; ba câu hỏi phục vụ đúng trục bài. | Một câu hỏi xuất hiện một lần, có thời gian đọc; không triển khai thành vòng tổng kết dài mới sau u29. |
| **u31** | BG-GV / M-G: callback nhận diện và câu hỏi học tiếp cụ thể sau payoff. | Lợi nhuận hay lịch nợ là CTA nội dung; mời đăng ký một lần, không mang quảng cáo/sponsor của mẫu sang. |

## Điều đã thay đổi và điều còn phải chứng minh

**Trong bản chữ:** hook ghi ngay chi phí gồm phát hành và kỳ lịch sử; trục hai lịch nối mở–thân–kết; u12–u14 thêm câu hỏi về nguồn lợi nhuận; phản biện ngắn có lời đáp; tư liệu thực tế được yêu cầu qua các media tag; u29 trả câu mở trước CTA. Đây là các triển khai riêng của chủ đề, không phải bê cấu trúc chi tiết/đối thoại mẫu rồi đổi tên.

**Chưa được tác vụ này xác nhận:** u12–u14 đúng mọi chi tiết nguồn mới; asset/license đã đủ; hình thật đã phủ bao nhiêu thời lượng; captions/cues khớp take; chuyển động hữu ích, giọng tự nhiên, nhạc/SFX đạt; bản mới hay hơn đối với người dùng. Tên tag `entity/factory/construction/report` và việc prose đã đổi không đủ kết luận các điểm đó.

Ưu tiên thực hiện tiếp theo theo prompt dự án:

1. Đối chiếu source/trang của u12–u14, thống nhất kỳ, đơn vị và phạm vi hỗ trợ; ghi đúng phần còn chưa biết về tiền nhận.
2. Chuyển từng media tag sang asset cụ thể và phân loại footage/ảnh/scan/đồ họa. Đo cả shot và thời lượng theo yêu cầu dự án; nghiên cứu ba kênh không đưa ra quota hình thật đã được chứng minh.
3. Căn cue theo đúng lời mới, kiểm `loi-phu-de` với `loi-doc`, giữ nghĩa khi phiên âm tên. Hash chỉ pin phiên bản, không đánh giá văn hay.
4. Kiểm các đoạn chuyển động trọn vẹn: mở u01–u03; bước ngoặt u11–u14; dòng tiền u17–u23; kết u25–u31. Xem subject/action/state thay đổi, nghe lời thực tế và sửa lỗi quan sát được.
5. Đo thời lượng take/video thật dưới 10 phút; 1.848 đơn vị chữ không phải duration đã đo. Ghi technical QA, editorial review và user approval riêng; giữ bản rejected và nguồn nguyên.

Tác vụ này chỉ ghi hai file tổng hợp. Không sửa kịch bản, prompt dự án, nguồn nghiên cứu từng nhóm, phim hay AGENTS; không xác nhận phát hành hoặc người dùng đã duyệt.
