# r07 — script / evidence follow-up

24/11/2026. **Agent review: không phát hiện blocker số liệu trong lời đã sửa; còn 2 P1 về nghĩa hình/chứng cứ và 1 sửa ký hiệu trước khi khóa hình.** Không phải người dùng phê duyệt, không phải xác nhận chất lượng chuyển động hay âm thanh. Chỉ ghi file này; không sửa script, timeline, code, ảnh hoặc giọng.

## Phạm vi và phiên bản đã xem

- Đọc toàn bộ script mới, toàn bộ text/metadata evidence của 24 scene trong `r07-directed/timeline.json`; đối chiếu CLAIMS-R02. Script và timeline **khớp text cả 24 scene**. Timeline dài **351,3 giây / 10.539 frame / 30 fps**, không có khoảng trống giữa các scene theo start/duration.
- Xem trực tiếp `review/art-contact.jpg`: 9 cảnh s01/s03/s07/s10/s12/s15/s19/s20/s23, mỗi cảnh 3 ảnh ở tỷ lệ thời gian 0,15/0,48/0,82. Đây là 27 ảnh, không phải 27 đoạn chuyển động hoặc các giây tuyệt đối.
- Mở ảnh crop nguyên kích thước của support, results, loans, payables, balances, interest để kiểm phần văn bản/số còn nằm trong ảnh. Đọc thêm `evidence.tsx`, `concepts.tsx` và `public/vingroup-directed/evidence.json` để phân biệt ảnh contact cũ với logic hiện tại. Không render thêm proof.
- SHA-256 script: `4168d9837228479343676da54bb038158bb381f3a5bbae4d6c70ea709c84fd27`; timeline: `bde7de4b6ed96c54c37f4201c4b1358cc3904b9c69bf8b3d446ff7c4c57a8126`; art-contact: `196d057b84625138c19af6a18db643133111c62a10e4a1207465220d20b6ca08`.

## Các nhận xét trước đã giải quyết — không yêu cầu làm lại

s01 đã nêu Vingroup, 75,8, lãi vay + phí và nửa đầu 2025; khung hook có Vingroup/6T2025 và câu hỏi ngày nào cũng chuyển. s09 đã gọi đúng khái niệm lợi nhuận thuần từ hoạt động kinh doanh và nêu quy mô âm/dương. s14 nói rõ khoản điều chỉnh đã nằm trong CFO. s20 dùng **tiền dự trữ**. s23 đã trả lời nguồn bổ sung tiền rồi đưa ba câu kiểm. Không cần thu lại toàn bài vì các nhận xét cũ.

s19 **có crop thật, có ô đầu/cuối kỳ**; không ghi thiếu. Code bridge hiện có nhãn `42.582`, `+70.749`, `−93.034`, `+53.904`, `+559`, `74.760`, dùng tổng tài chính thuần đúng quy mô. Main agent báo đã sửa footer đã dời khỏi caption; không mở lại hai sửa này từ ảnh contact cũ. Không yêu cầu thêm một lần trừ trả gốc vào bridge.

## P1-1 — s10: crop cắt ngang chính chú thích dùng để chứng minh người tài trợ

**Bằng chứng:** `evidence/support.png`, `cropPDFPoints=[115,198,449,390]`; art-contact hàng s10 ở cả ba ảnh. Số **23.011.492** đúng và box đang trỏ đúng dòng. Tuy nhiên chú thích (i) bị cắt mép phải: dòng đầu dừng giữa “Chủ tịch Hội …”; dòng tiếp theo cũng mất phần cuối. Đây là cắt mất nội dung nguồn, không chỉ chữ bị thu nhỏ. Ô hiện tại chỉ khoanh số tài trợ, chưa dẫn mắt đến chú thích khi lời nói “Báo cáo giải thích”.

**Phạm vi thời gian:** s10 **124,467–137,633s**. Cue “Báo cáo giải thích” tại local **5,52s**, tức global **129,987s**; câu phân biệt với tiền khách bắt đầu local 10,40s, global 134,867s.

**Sửa cụ thể, không đổi lời:** giữ crop/hộp số cho câu đầu; ở cue 5,52s chuyển sang **crop riêng đủ toàn chiều ngang chú thích (i)** từ PDF p84 / trang in81, bao trọn câu nói về chủ yếu tài trợ không hoàn lại, Chủ tịch HĐQT, Công ty VinFast và thỏa thuận tài trợ vốn. Nới biên đến hết câu nguồn thực tế, không chỉ phóng to ảnh đã mất chữ. Khoanh phần “chủ yếu … không hoàn lại … Chủ tịch … VinFast” ở crop này, giữ đến hết lời giải thích; nếu chữ vẫn quá nhỏ thì chia theo dòng nguồn, không vẽ lại một câu như thể scan nguyên bản.

**Điều kiện đóng:** ảnh gốc mới không cụt bất kỳ từ nào của chú thích đang viện dẫn; box không che dấu/số; proof render cho thấy đúng chú thích vào câu giải thích. Không đổi `23.011.492` thành tổng thu nhập khác `24.042.668` hoặc lợi nhuận khác `20.164.490`. Không biến tài trợ ghi nhận thành tiền mặt còn nguyên.

## P1-2 — s23: nhãn nguồn tiền đang gắn vào mũi tên tiền đi ra

**Bằng chứng:** cả ảnh s23-0.15 và s23-0.48: tài khoản ở trái, hóa đơn **DÒNG RA** ở phải; mũi tên trái → phải mang nhãn **“Kinh doanh + tài chính bổ sung tiền”**. `Recap()` hiện giữ đúng bố cục này. Người xem nhìn thấy nguồn tiền được mô tả như tiền rời tài khoản, trái nghĩa với lời.

**Phạm vi:** s23 global **319,100–341,267s**, phần cơ chế trước cue “ba điều” local16,34s. Cue tiền kinh doanh local1,74s; tài chính local2,92s; đầu tư/trả gốc local4,78s.

**Sửa cụ thể, không đổi lời:** hai nguồn bên trái có nhãn `KINH DOANH` và `TÀI CHÍNH THUẦN` → mũi tên **vào** một tài khoản ở giữa; từ tài khoản → cửa `ĐẦU TƯ` ở bên phải. Trả gốc là một dòng ra **bên trong hoạt động tài chính**: nếu muốn minh họa nó riêng, đổi nhánh nguồn tài chính thành `HUY ĐỘNG VỐN` và tách `TRẢ GỐC VAY` ở nhánh ra, ghi mô hình khái quát, không cộng số thuần tài chính lần nữa. Cách sửa tối thiểu: bỏ mũi tên gây ngược nghĩa, dùng hai nhóm chữ `Nguồn bổ sung: kinh doanh; tài chính thuần` và `Dòng ra: đầu tư; trả gốc đã nằm trong tài chính` quanh tài khoản.

**Điều kiện đóng:** mũi tên vào/ra đúng với nhãn; không trình bày `CFO + CFF thuần − đầu tư − trả gốc` như một phương trình. Lời s23 có thể giữ nguyên vì đang mô tả các dòng, chưa làm phép cộng trừ sai.

## Sửa ký hiệu có căn cứ — s04, không cần đổi giọng

`Average()` hiện vẽ **`13.716,558 ÷ 181 = 75,8`**. Kết quả thực là 75,782088… nên đổi riêng dấu **`=` thành `≈`**; lời đã nói “khoảng” đúng. Cue kết quả local4,42s, global **44,820s**. Không liên quan các dấu phân cách bridge mà main đã sửa. Đây là sửa nhỏ nhưng cần làm trước khi khóa phương trình vì video đang nhấn mạnh cách đọc số chính xác.

## Crop boxes còn lại và nhận xét không chặn lời

Metadata rawValues/page/printedPage của 11 evidence entry khớp bảng CLAIMS: expense13/10, interest83/80, paid15/12, profit13/10, results13/10, support84/81, cfo15/12, payables15/12, investment15/12, loans16/13, balances16/13. Các tọa độ box chuẩn hóa đều nằm trong ảnh. Điều này không tự chứng minh mọi box đã render trúng glyph; chưa có frame evidence đầy đủ cho tất cả cảnh.

Trong 6 crop đã mở, đúng số mục tiêu và đúng quan hệ dòng: results có **(9.005.567)** và **20.164.490**; loans có **130.466.811** và **(78.157.850)**, phân biệt dòng thuê tài chính **(85.334)** bên dưới; payables giữ đủ loại trừ lãi vay/thuế TNDN; balances có **42.582.366**, **558.894**, **74.759.825**; interest có **12.650.399** và phí phát hành **1.066.159**. Không phát hiện box chọn nhầm số ở các ảnh contact s03/s10/s19 được cung cấp. Không yêu cầu tạo lại các crop này ngoài chú thích support bị cụt.

Hai ghi chú nhỏ cho pass hình:

- `EvidenceScene` tô dòng đầu của mọi value chứa `/` màu đỏ, dòng sau màu xanh. Cách này đúng cho s09 âm/dương nhưng đảo quy ước vào/ra ở **s17**: +130.467 đang đỏ, −78.158 xanh. Cho s17 màu xanh vào/đỏ ra hoặc dùng màu trung tính và ghi từng nhãn `Thu từ đi vay` / `Trả gốc vay`. Chưa có s17 trong contact nên đây là phát hiện từ code, không phải chứng kiến frame xuất. Có thể giữ take hiện tại; thêm “vay” vào label đủ làm rõ phạm vi gốc vay, tránh ngụ ý bao gồm thuê tài chính.
- Làm tròn giữa giọng và diễn giải số hiện khác độ chính xác (ví dụ s16 nói khoảng93.000, evidence ghi93.034; s19 nói42.600/gần74.800, hình ghi42.582/74.760) nhưng **không sai số**: đều quy về số gốc, bridge đã ghi “số làm tròn”. Không mở thêm lỗi giả hoặc yêu cầu thu lại vì khác cấp làm tròn.

## Phần chờ moving proof

Main đang triển khai vật tư và giao dịch; không lặp yêu cầu “thiếu media/hành động” như blocker mới chỉ từ ba ảnh. s07/s12/s15/s18/s20/s21 cần xem proof chuyển động để kiểm tác nhân, tiền rời/đến tài khoản, nghĩa vụ còn lại và hạn trả giữ nguyên; chưa kết luận đã đạt hoặc đã thất bại. Không suy tốc độ, SFX sync, no-logo toàn video hoặc cú liên tục từ contact sheet. Các crop tài liệu được mở không chứa biểu trưng; ảnh xe nhỏ trong contact không đủ để kết luận kiểm logo toàn độ phân giải.

**Kết luận follow-up:** lời đã sửa phù hợp các claim lịch sử được cung cấp. Ưu tiên cắt lại chú thích s10 và sửa hướng nghĩa s23; đổi dấu xấp xỉ s04 trong cùng pass hình. Các phần chưa có moving proof giữ trạng thái chưa kiểm, không biến thành yêu cầu xin người dùng duyệt hoặc chứng nhận người dùng đã duyệt.
