# Tổng hợp ba kênh — bản sửa Vingroup / OVA

**Chỉ thị trực tiếp mới nhất: không bất kỳ logo trong video/thumbnail.** Giữ Cú Đèn là linh vật theo yêu cầu riêng. Quy tắc này thay thế bố trí logo trong ảnh/tài liệu mẫu; hồ sơ nghiên cứu không cấp ngoại lệ.

23/11/2026. **Vingroup r01: REJECTED — người dùng bác vì thiếu hình thực tế và lời văn yếu.** Technical pass, bản review lời trước đó và việc xuất được MP4 không thay đổi trạng thái này. Bản nâng cấp hiện là công việc đang triển khai, chưa được người dùng duyệt.

Đã đọc đầy đủ ba `RESEARCH.md`, `workflows/reference-video/vingroup_upgrade_content.py` và `workflows/reference-video/OVA_PROJECT_PROMPT.md`. Bản tổng hợp này đọc bằng chứng qua hồ sơ từng nhóm; không tự nhận đã xem/nghe lại cả chín video. Xem [đối chiếu từng unit](APPLIED-LESSONS.md) để phân biệt điều đã có trong script với điều còn phải chứng minh trong bản dựng.

## Phạm vi bằng chứng

| Hồ sơ | Xác minh kênh gốc | Nội dung đã kiểm theo hồ sơ |
|---|---|---|
| [Lóng](long/RESEARCH.md) · [sources](long/sources.json) | [@Longngghienn](https://www.youtube.com/@Longngghienn), ID `UCF-8rX3Rg44mnz5sPz3Mnlg`; channel và ba watch-page metadata khớp, có cờ verified | Toàn caption 3 video; 144 frame chọn mẫu / 12 sheet ở đầu, giữa, cuối và các cơ chế. Caption TCG tái sử dụng có kiểm; media xem hình tải mới vì file cũ không còn ở đường dẫn receipt. |
| [Học viện Bò và Gấu](bo-va-gau/RESEARCH.md) · [sources](bo-va-gau/sources.json) | [@HocvienBovaGau](https://www.youtube.com/@HocvienBovaGau), ID `UCQ0Rm899RpYkdH3Ssyczt4w`; channel–video metadata khớp | Toàn caption 3 video; 39 thời điểm 360p, 3 thumbnail. Bộ 36 ảnh độ phân giải thấp lặp các mốc không được cộng thành quan sát mới. |
| [Mèo Giải Thích](meo-giai-thich/RESEARCH.md) · [sources](meo-giai-thich/sources.json) | [Kênh theo ID](https://www.youtube.com/channel/UCyIhe2wP5vbbFj6DFqdCbtg), handle trả về `@MèoGiảiThích`; channel–video metadata khớp | Toàn caption 3 video; 60 frame / 6 sheet, 3 thumbnail. Giữ xung đột title/ngày của cùng video Vingroup trong hồ sơ, không đếm thành case khác. |

Tổng phạm vi ghi nhận: **9 video, caption hoàn chỉnh, 243 thời điểm hình chọn mẫu**. Đây không phải phủ hình toàn thời lượng hay kiểm mọi tài sản của từng phim. Cả ba hồ sơ **chưa xem AV liên tục, chưa nghe đánh giá giọng/SFX, chưa đo retention hoặc hiệu quả thumbnail**. Timestamp từ caption/seek là gần đúng; không suy cut list, easing, phoneme timing, tốc độ đọc nghe được hoặc phần trăm footage toàn phim. Caption tự động có lỗi; số liệu và cáo buộc trong mẫu chưa trở thành fact-check của dự án. Không dùng tuyên bố nghiên cứu 12 video trong tài liệu đính kèm như bằng chứng đã kiểm.

Các nhóm đã dùng web và metadata/caption YouTube trích qua yt-dlp để bổ sung khi web fetch bị footer/throttled; chi tiết và hash ở từng `sources.json`. Không dùng thống kê ngoài để khẳng định doanh thu, khán giả hay thủ pháp làm tăng lượt xem. Không xác minh pháp nhân hay quyền sở hữu mọi ảnh bên trong video chỉ từ handle/cờ verified.

## Video nguồn và kỹ thuật đáng học

| Video gốc | Quan sát cụ thể từ hồ sơ | Vận dụng riêng cho Vingroup |
|---|---|---|
| Lóng — [Nail](https://www.youtube.com/watch?v=hHKah11CH_c) | 03:12–03:22: mạng truyền nghề chưa đủ nếu không có khách. 09:00–09:25: cùng phố tăng tiệm rồi các giá đổi 30/25/20. | Chương sau giải phần chương trước chưa giải; một công trình/hai lịch phát triển qua các trạng thái. Không chép câu chuyện tiệm nail. |
| Lóng — [Buffet](https://www.youtube.com/watch?v=kOAFJKXNt2g) | 02:35–03:15: phép tính giá vé → nguyên liệu → chi phí khác → phần còn lại. 10:53–11:10: thử mô hình tốt bằng điều kiện đủ khách. | Tách cấu phần chi phí, rồi đổi từ quy mô sang điều kiện xoay tiền. Không lấy tiêu đề tuyệt đối của mẫu làm chuẩn kết luận tài chính. |
| Lóng — [TCG](https://www.youtube.com/watch?v=gNznfzAUiLw) | 09:39: in nhiều nhưng sao vẫn hiếm? 10:50–11:05: giữ một thẻ và thêm callout góc/cạnh/bề mặt/căn giữa. | Giữ dòng báo cáo làm điểm neo, soi nhãn/đơn vị/cấu phần trước khi chuyển thước đo; không bê thẻ, IP hoặc số đầu tư sang phim. |
| Bò và Gấu — [Mì gói](https://www.youtube.com/watch?v=onE9lph5pzo) | 00:33–01:14 phản biện “mọi gói mì đều rẻ”; các phân khúc nối qua cách dùng/giá. Kết chưa phân xử hoàn toàn lời hứa “số 1”. | So các dòng bằng cùng tiêu chí; payoff phải trả đúng hook, không chỉ hỏi sở thích. |
| Bò và Gấu — [Mixue](https://www.youtube.com/watch?v=jWzvu5iFUVQ) | 02:52–04:59: nhượng quyền → bộ máy cung ứng. 06:46–08:18: mở rộng tạo áp lực cho người vận hành. | Từ nguồn vốn hỗ trợ đầu tư sang nghĩa vụ/điều kiện. Không nhập quy kết động cơ hoặc kết luận về bên nhận quyền vào case Vingroup. |
| Bò và Gấu — [Gia vị tuổi thơ](https://www.youtube.com/watch?v=-lK9luofdtU) | 00:31–02:38: mở lon, pha/chấm, tái dùng vỏ hộp; 10:40–11:03 quay về căn bếp. | Dùng một không gian/đối tượng xuyên suốt, hành động trước thuật ngữ; callback cần thêm ý nghĩa. Không làm phim thành danh sách thương hiệu. |
| Mèo — [Vingroup](https://www.youtube.com/watch?v=ufOUOsshn1M) | 02:37–11:10: đặt câu hỏi vào dòng báo cáo, tách kết quả rồi mới đổi bảng. 21:01–22:05: bán chịu trước tên dòng tiền. | Lợi nhuận do đâu → tiền về lúc nào là bước ngoặt mới. Nguồn số vẫn là báo cáo sơ cấp, không lấy suy đoán đối thủ làm chứng cứ. |
| Mèo — [Kinh tế nhập môn](https://www.youtube.com/watch?v=ajSgPQMVSiw) | 00:00–02:07: thiếu thời gian → phải chọn → trao đổi. Khoảng 08:00 gọi lại 24 giờ. | Thuật ngữ xuất hiện khi một nhu cầu giải thích vừa phát sinh. Không gom nhiều khái niệm hoặc dùng ví dụ giản lược thành định luật. |
| Mèo — [Phòng gym](https://www.youtube.com/watch?v=C88INzmoxik) | 11:10–15:10: thu tiền gói dài hạn → nghĩa vụ nhiều năm → mở rộng làm chi phí tăng; 17:30–cuối trở lại quyền lợi khách. | Tiền có mặt chưa xóa nghĩa vụ; giải bằng công trình/hóa đơn của mô hình riêng, không dùng lại thẻ gym, joke, số hay nhân vật. |

Lóng nổi bật ở câu hỏi nối tầng; Bò và Gấu ở vật thể/đối thoại/nhận diện tình huống; Mèo ở đổi thước đo và kết luận nhỏ dựa trên báo cáo. Đây là diễn giải biên tập, không phải công thức chung đã đo hiệu quả. Một số mẫu chủ yếu 2D; **yêu cầu tăng hình thật đến từ phản hồi người dùng**, không từ một tỷ lệ được đo ở ba kênh.

## Quy tắc áp dụng hiện tại

- Giữ hướng OVA hiện hành, Cú Đèn canonical, giọng theo prompt dự án; không kéo gallery 3D/Nhật Phong từ tài liệu cũ trở lại. Các video kênh mẫu chỉ dạy thủ pháp; không cấp quyền lấy media, mascot, lời, ví dụ độc đáo, nhạc hay sponsor.
- Lời mới có một câu hỏi và ẩn dụ “hai lịch”. Mỗi unit phải thêm cơ chế, chứng cứ hoặc hệ quả; hạn chế các câu chỉ bảo người xem đừng kết luận mà không cho phát hiện mới.
- Tách **footage chuyển động thật / ảnh thật / trang tài liệu / đồ họa**. Mục tiêu 25–30% shot quay thật trong `OVA_PROJECT_PROMPT.md` là mục tiêu sản xuất, **không phải số đo của nghiên cứu**. Đo cả thời lượng; không gọi scan BCTC là footage hay đếm flash stock như một đoạn minh họa hoàn chỉnh.
- `media=['factory',…]` mới là yêu cầu tìm hình. Chỉ ghi đã áp dụng hình khi có asset cụ thể, crop đã xem, căn cứ quyền dùng, khoảng dùng và render kiểm được. Stock chung cần nhãn minh họa; mặt tiền/nhà máy không chứng minh dòng tiền, tiến độ hoặc khoản nợ cụ thể.
- Giữ r01 và bằng chứng bị bác. Bản mới phải được xem chuyển động, nghe exact take và kiểm kết quả; source/hash/ASR/đủ frame không tự thành editorial hoặc user approval.

## Prompt bổ sung ngắn cho phần còn thiếu

Prompt dự án đã bao phủ nhận diện, giọng, nghiên cứu, viết và QA. Phần cần làm cụ thể hơn là **truy từ bài học tới unit, từ media tag tới asset, và từ thay đổi tới bằng chứng**. Dùng đoạn sau cùng prompt hiện có; không sửa prompt gốc trong tác vụ này:

```text
Đọc ba RESEARCH.md và APPLIED-LESSONS.md. Giữ trạng thái r01 rejected vì thiếu
hình thật/prose yếu. Học kỹ thuật rồi triển khai lập luận Vingroup bằng nguồn sơ cấp;
không dùng claim, câu kể, ví dụ hay tài sản kênh mẫu làm nội dung của mình.
Với mọi unit, ghi: câu hỏi vừa giải → phát hiện mới → lý do đi tiếp;
source/trang/kỳ/đơn vị → hình cần thấy → asset cụ thể/license/crop/khoảng dùng.
Media tag chỉ là kế hoạch. Tách footage, ảnh, scan và đồ họa; đo shot lẫn thời lượng.
Thiếu hình đúng nghĩa thì tìm thêm hoặc sửa câu, không lấp bằng ảnh gần chủ đề.
Mỗi lần đổi lời phải làm mới cues và map theo đúng text/hash; kiểm lời gốc với lời TTS.
Rà riêng u12–u14 về nguồn lợi nhuận/tài trợ và u17–u23 về tiền thuần/tài trợ;
không suy nguồn tiền cụ thể từ bảng tổng hợp hoặc cộng lãi/thuế lần hai.
Mỗi unit chỉ ghi trạng thái cao nhất có chứng cứ: trong script / đã chọn asset /
đã dựng / đã kiểm render / người dùng duyệt. Xem và nghe đoạn đầu–giữa–cuối;
sửa phát hiện thật trước xuất dài, giữ nguồn và các bản trước.
```

Đây là bổ sung vận hành trong hồ sơ nghiên cứu, không xác nhận bản mới đã đạt các bước trên. Tác vụ tổng hợp chỉ ghi `README.md` và `APPLIED-LESSONS.md`.
