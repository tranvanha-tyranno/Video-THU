# r10 — relevance / crop audit

24/11/2026. **Tư liệu hiện tại phù hợp vai trò bối cảnh theo receipt, không ảnh nào chứng minh giao dịch. Còn crop có chữ thương mại cần loại khỏi hình dùng. Audio r10 trùng byte r09.** Đây là review tài sản/timeline; chưa xem hoặc duyệt phim r10. Chỉ ghi file này, không đổi manifest, script, audio hay renderer.

Đã đọc19scene và manifest, mở trực tiếp8JPEG public cùng các vùng chữ ở kích thước pixel gốc. Manifest giữ sourceURL Commons, tác giả, license, sourceSHA/crop; cả8JPEG khớp `sha256` receipt. Tên thực thể/địa điểm dưới đây **theo hồ sơ nguồn hiện có**, không phải tái định vị độc lập hoặc xác minh quyền sở hữu hiện tại. Không suy quốc gia/châu lục từ mặt người hay tên clip. Chấp nhận bỏ toàn bộ generic worksite và ảnh trích của chúng, không tái dùng bằng nhãn minh họa/crop an toàn.

## Tám ảnh: đúng danh từ nào, crop còn gì

Đối chiếu `r10-clarity/assets/media-manifest.json`; ảnh tại `cinematic/public/vingroup-clarity-film/media/`. Tọa độ đề nghị dưới đây là **trên JPEG hiện tại**, `[left,top,right,bottom]`, chưa sửa file.

| Ảnh | Bối cảnh nguồn đã ghi; giới hạn nghĩa | Kiểm pixel / đề nghị cho main |
|---|---|---|
| `times-city.jpg` | Commons `VinGroup_Times_City.jpg`, Nguyen QuocTrung, CC BY-SA4.0. Bối cảnh khu nhà theo receipt; không đủ biển địa điểm trong ảnh để tự xác nhận tên dự án. | Chữ đỏ ở chân nhà khoảngx930–990,y1005–1025. Bỏ dải dưới; crop gợi ý `[0,0,1920,970]`. Không khẳng định toàn khung sạch chữ. |
| `central-river.jpg` | Commons `Landmark_81_(32099609868).jpg`, Christine und Hagen Graf, CC BY2.0. Landmark/Central Park theo receipt; có công trình/cần cẩu trong ảnh tư liệu, không xác lập tiến độ6T2025. | Có biểu trưng/chữ đỏ trên khối thấp khoảngx1170–1215,y990–1007. Crop phía trên `[0,0,1920,940]` giữ tháp và bỏ vùng này. |
| `ocean-water.jpg` | Commons `The_grand_voyage_vinhomes_ocean_park_3.jpg`, Wkpd.donhat89, CC BY-SA4.0. Phố giải trí/thuyền trang trí; **không phải căn hộ đang bàn giao**. | Thấy chữ trên thuyền, biển `Cocktail Bar` và dấu trên cờ. Hiện **không scene nào gọi ảnh này**: giữ không dùng; không thêm chỉ để đủ8ảnh. |
| `landmark-dusk.jpg` | Commons `Ho_Chi_Minh_City_panorama_2019_(cropped).jpg`, Lê Minh Phát, CC BY2.0. Tháp/đô thị, không phải bằng chứng chi đầu tư của kỳ. | Có cụm chữ sáng trên thân tháp khoảngx880–985,y895–915 và nhiều biển ở chân/đường phốy2300+. Không gọi crop trung tâm mặc nhiên sạch. Ưu tiên `landmark-night` thay ảnh này nếu chưa có crop loại hết chữ được kiểm. |
| `vf8-side-safe.jpg` | Commons `VinFast_VF_8_DSC_8474.jpg`, Alexander Migl, CC BY-SA4.0; chuỗi crop loại rear-emblem/wordmark có receipt. Chỉ chứng minh **xe VF8**, không xác nhận địa điểm Việt Nam, nhà máy hoặc khoản tài trợ đã chuyển. | Không thấy logo/wordmark rõ trong derivative936×440 đã mở. Không mở rộng ra asset cha; không phóng lớn quá mức làm hình thân xe mờ. |
| `royal-city.jpg` | Commons `Vinhomes_Royal_City.jpg`, Ltn12345, CC BY-SA4.0. Mặt đứng/căn hộ Royal City Hà Nội theo receipt; nhà đã hiện hữu, không thể thay hành động xây. | Không thấy logo/wordmark rõ ở ảnh đã mở. Dùng kiến trúc làm neo bối cảnh, không gọi đây là căn hộ của giao dịch ví dụ. |
| `royal-entrance.jpg` | Commons `Vinhomes_Royal_City_Hanoi.jpg`, Ltn12345, CC BY-SA4.0. Ngoại cảnh/tòa nhà; **không có người giao chìa khóa/vật tư/hóa đơn**. | Không thấy logo/wordmark rõ. Không đặt headline “đã giao/đã trả” lên ảnh rồi coi là hành động đã được thể hiện. |
| `landmark-night.jpg` | Commons `The_Landmark_81_at_night.jpg`, Toanvungtau, CC BY-SA4.0. Bối cảnh Landmark81/TP.HCM theo receipt; phù hợp kết phim. | Không thấy logo/wordmark rõ trong ảnh và vùng chân tháp đã kiểm. Vẫn kiểm crop/pan thực tế khi xuất; đây không là chứng nhận mọi khung sạch logo. |

License là thông tin receipt, không phải một lần kiểm pháp lý mới. Không ảnh nào ghi nhận ngày thu tiền, bên chuyển/nhận, số dư, trạng thái quá hạn hoặc nguồn vốn của một dự án. Không nhận ảnh tư liệu là ảnh chụp đúng6T2025.

## Mapping19đoạn: ảnh cho danh từ, cơ chế cho hành động

**Ảnh** = bối cảnh thực thể. **Nguồn** = scan báo cáo, loại bằng chứng riêng. **Mô phỏng** = trước→hành động→sau, không phải ảnh+title/arrow. Các tên ảnh dưới đây bỏ đuôi `.jpg`; mọi lần dùng chịu điều kiện crop ở trên.

| Unit | Ảnh có thể phục vụ | Phần phải làm bằng nguồn / mô phỏng, không được suy từ ảnh |
|---|---|---|
| n01 | times-city: khu nhà, nhóm doanh nghiệp. | Nguồn trang10 cho75,8/lãi+phí/kỳ; ảnh không chứng minh trả tiền mỗi ngày. |
| n02 | royal-entrance: bối cảnh căn hộ trước phần ví dụ. | Cú giới thiệu; thiết lập người mua/chủ đầu tư/nhà thầu bằng mô hình, không gán tòa nhà là giao dịch thật. |
| n03 | royal-city chỉ làm neo nếu cần. | Scan13.716.558 triệu→đổi đơn vị÷181≈75,8. Không phủ ảnh liên tục dưới phép tính/chữ lặp. |
| n04 | Không cần ảnh cho một dòng lãi/phí. | TM32: tách thành phần lãi và phí có tên. Nhà chụp thật không giải được cấu phần này. |
| n05 | royal-city chỉ nối danh từ công trình. | **Mô phỏng bắt buộc:** lãi phát sinh/ghi chi phí khi tiền còn→đến hạn chuyển tiền, giảm phải trả. |
| n06 | times-city bối cảnh nhóm, không quầy ngân hàng. | Scan trang12/mã14 chứng minh tiền lãi đã trả; đối chiếu phạm vi khác chi phí, không biến chênh lệch thành nợ chưa trả. |
| n07 | royal-city cho dạng nhà ở, không tiến độ xây. | **Mô phỏng:** buyer chuyển ứng trước→developer có tiền→nghĩa vụ giao nhà vẫn còn; không dùng ảnh nhà hoàn thiện thay cảnh nhà dở. |
| n08 | royal-entrance không thể phục vụ “vật tư đã tới”. | **Mô phỏng:** vật liệu tới/công trình thêm vật tư→hóa đơn kỳsau→tiền chưa giảm và nghĩa vụ còn. Không quay lại clip generic. |
| n09 | royal-entrance chỉ làm ngữ cảnh căn hộ. | **Mô phỏng:** chìa khóa đổi tay→nhà đã giao/phần phải thu còn→hóa đơn tới hạn. Ảnh ngoại cảnh không chứng minh bàn giao. |
| n10 | royal-city thể hiện tài sản có giá trị. | **Mô phỏng:** ngày thu trượt, hạn chi giữ nguyên→thiếu tiền đúng hạn; căn nhà không tự đổi thành tiền. |
| n11 | central-river đã crop: quy mô tài sản/nhóm. | Scan PAT dương; nguồn lợi nhuận/tiền là câu hỏi khác. Không gán PAT hợp nhất cho riêng tòa tháp. |
| n12 | vf8-side-safe cho danh từ VinFast. | Scan số và chú thích tài trợ; ghi nhận thu nhập không tạo ra cảnh tiền chuyển vào ngân hàng hoặc tài khoản còn nguyên. |
| n13 | royal-city chỉ khi trở về ví dụ. | Scan CFO→chỉ thành phần đã tính lãi/thuế/phải trả; mô hình tổng–thành phần, không trừ/cộng lần nữa. |
| n14 | Không dùng ngoại cảnh royal-entrance thay nhà thầu. | Scan mã11 rồi **gọi lại hóa đơn/tiền chưa chi** của n08. Không bịa chuyển tiền vào hoặc nhà thầu quá hạn. |
| n15 | landmark-night hoặc crop dusk hợp lệ: danh từ tài sản. | Scan CFI âm; đối chiếu dòng tiền, không đồng nhất93.000 với chi phí xây tháp đang chụp. |
| n16 | times-city chỉ neo quy mô nhóm. | Scan gross vay/trảgốc rồi CFF53.903.711; mô hình vào–ra→tổng thuần. Không xem ảnh là nguồn tiền hoặc trừgốc sau CFF lần nữa. |
| n17 | royal-city có thể mở lại căn hộ ví dụ. | **Mô phỏng:** lender khác buyer→cho vay→trả nhà thầu→nợ mới/ngày trả mới còn. Chưa có thu tiền khách thì không tất toán nợ. |
| n18 | times-city khép bối cảnh đầu phim. | Mô hình kinh doanh+CFFthuần→tiền→đầu tư; gọi lại nguồn/hạn trả, không truy từng đồng vào dự án thật. |
| n19 | landmark-night làm nền kết/CTA. | Cú nhắc cách đọc kỳ/chỉ tiêu/hạn; không thêm montage chứng minh giao dịch hoặc logo sting. |

**Điểm giữ cho renderer:** cùng căn hộ và hóa đơn xuyên n07–n10/n14/n17; từng nhịp chỉ một hành động,2–3đối tượng hoạt động, phần còn lại lùi về bối cảnh. Không treo cả cast, building, ví, ngân hàng, hóa đơn, lịch và đoạn văn đồng thời. Ảnh, scan và mô phỏng có nhiệm vụ khác nhau; không áp tỷ lệ để tự gọi cân bằng hoặc dùng bảng này duyệt phim.

## Kiểm tệp và audio

Timeline đọc có19scene,8asset đều `photo`, **chỉ7ảnh được scene gọi**; không có `.mp4` hoặc secondary generic. Public media đúng8JPEG, không có clip/ảnh trích worksite cũ. Đây là kiểm dữ liệu đầu vào, chưa chứng minh renderer không tham chiếu cứng tới media khác.

`r09-documentary-film/audio/final-mix.wav`, `r10-clarity/audio/final-mix.wav` và public `vingroup-clarity-film/final-mix.wav` **trùng byte**, cùng64.806.478bytes/SHA-256 **d4356ac3688acd2272ea928ced7185fa60f65171560f9f94cb5f1e78d9e7fdad**; PCM stereo16bit/48kHz/16.201.600sample =337,533s, khớp10.126frame/30fps. R10 chỉ có finalmix, không có19take riêng để tuyên bố đã so từng take. Không nghe audio hoặc kiểm masterAAC trong lượt này.

Pin: timeline **b88a15f9d27c236a7248f3ebab8434e8e86b8278167e9a4fca387584810f1b5c**; manifest **5659dc77316b39ca3f4e6b672fdac62b98c7de03da92363cfbf070a60b1ae997**; script/timeline text khớp freeze **63aa306bd3e59e14e16361e2ee6d17bde78cb4694973dd8abb249c65eaf73086**. Chưa xác nhận hết chữ rối/chật mô hình/no-logo của phim chưa xem. Các crop được đề nghị là việc cho worker sở hữu hình, không chỉnh ở lượt audit này.


## Follow-up — hai crop mới và allowlist sáu ảnh

24/11/2026. **Đóng hai lỗi vùng chữ đã chỉ ra ở times-city/central-river trong phạm vi JPEG mới.** Đã mở trực tiếp cả hai ảnh public sau crop: dải chữ đỏ/chân nhà của bản cũ không còn trong ảnh. Không thấy logo/wordmark rõ mới trong hai crop đã mở; chưa xem final render để xác nhận mọi khung.

| Tệp public hiện tại | Kích thước / crop trên derivative cha | SHA-256 thực tế, khớp manifest |
|---|---|---|
| times-city.jpg |1920×970 / `[0,0,1920,970]` |`36bc5511669561075947604e37aabc9896f5b7b92d511834c6054e746c53b3ad` |
| central-river.jpg |1920×940 / `[0,0,1920,940]` |`66259cc654a3844c5368f14c1441b59836f3896ee16e39ee0c28d90902297448` |

Kiểm cả6JPEG public: hash và kích thước đều khớp6entry manifest; tập tên file public bằng đúng allowlist. `ocean-water.jpg` và `landmark-dusk.jpg` không còn ở public media/manifest. n15 đã dùng `landmark-night.jpg`; cả19scene chỉ tham chiếu asset trong allowlist, không secondary ngoài danh sách. Vì vậy các đề nghị cũ về hai ảnh đã loại không còn là lỗi đầu vào hiện tại.

Manifest và `timeline.assets` giống nhau; timeline batch và timeline public trùng hash. `cropPixels` cũ được giữ như bước nguồn→derivative cha; `r10CropOnParent` ghi bước crop mới, không mâu thuẫn khi đọc đúng chuỗi provenance. Hai derivative cha tại `assets/prior-crops/` khớp `parentDerivativeSHA256` trong manifest. Giữ archive, không cần dọn/xóa nguồn cũ.

Pin mới: manifest `cf59f329c4654a533b5fc8a534fd4745c1e317c8718fe70d3ba3c3b8aba1324a`; timeline `e471e6e7d52418ecfcc6b834c7f72848d79b1216616ab827a9d492d958aa554b`. Các số lượng/hash8ảnh ở phần trước là snapshot lịch sử, thay bằng6ảnh ở lượt này.

Không có lỗi crop/hash còn lại được xác định trong phạm vi kiểm mới. Tư liệu vẫn chỉ là **bối cảnh thực thể theo receipt**, không phải footage độc quyền, chứng cứ giao dịch, hay xác nhận trạng thái hiện tại của mọi tài sản Vin. Mapping19đoạn và yêu cầu mô phỏng cho trao đổi/thanh toán vẫn áp dụng. Chỉ nối review; không đổi ảnh, manifest, renderer, audio hoặc archive. Chưa duyệt phim chưa xem.
