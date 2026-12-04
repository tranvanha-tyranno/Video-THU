# iPhone 30 triệu, Apple lời bao nhiêu?

Tập Sự thật ẩn giấu dùng cấu hình Hòa Phát r08, bảng mở và logo OVA từ tài sản nhận diện r09, giọng OVA6 trên máy và nhân vật OVA. Khung ngang 1080p30. Bối cảnh đi từ quầy điện thoại đến hóa đơn, báo cáo, bàn tính và sổ chi phí.

## Số liệu

- Giá 30 triệu là giả định. Với giao dịch trực tiếp có thuế GTGT 8%, giá trước thuế là 30.000.000 ÷ 1,08 ≈ 27.777.778 đồng. Apple Việt Nam ghi giá đã gồm thuế và trang iPhone 18 Pro 256 GB ghi 2.888.815 đồng thuế trong giá 38.999.000 đồng, tương ứng thuế suất 8% tại thời điểm đối chiếu. [Trợ giúp hóa đơn](https://www.apple.com/vn/shop/help/payments) · [Ví dụ thuế trên Apple Store Việt Nam](https://www.apple.com/vn/shop/buy-iphone/iphone-18-pro/m%C3%A0n-h%C3%ACnh-6%2C3-inch-256gb-b%E1%BA%A1c)
- Apple ghi biên lãi gộp Products 39,3% cho FY2026, trang in 27, trang PDF 30. Hàng Products gồm iPhone, Mac, iPad, Wearables, Home and Accessories. Báo cáo năm tách doanh thu iPhone ở trang 26 và ghi chi phí nghiên cứu, bán hàng, quản lý ở trang 27. [Apple Form 10-K FY2026](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm)
- Mốc minh họa là (30.000.000 ÷ 1,08) × 39,3% ≈ 10.916.667 đồng lãi gộp. Tính từ giá trực tiếp trước thuế và giả định áp cùng biên lãi gộp. Giá bán lẻ của đại lý chưa cho biết doanh thu Apple ghi nhận ở kênh phân phối. Báo cáo không công bố lãi ròng hay lãi gộp theo từng chiếc. [Apple Form 10-K FY2026](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm)

## Dựng lại

- `script.json` có kịch bản, lời phiên âm và diễn biến của từng câu.
- `timeline.json` ghi mốc đọc, tư thế Cú Đèn và các khoảng footage. `qa/audio-cues.json` ghi vị trí hiệu ứng và nguồn âm thanh CC0.
- `originals/IPHONE-FOOTAGE-SOURCES.md` có tác giả và giấy phép của tư liệu thật. `qa/verified.json` ghi đoạn thực tế dùng trên bản xuất. Cảnh thật minh họa thao tác với iPhone, không gắn với mẫu hoặc giao dịch 30 triệu cụ thể.
- Ở thư mục gốc của repo, tạo giọng bằng `.cache/vieneu-clone-venv/Scripts/python.exe videos/2026-11-25-iphone-loi-bao-nhieu/voice.py`. Sau đó chạy `python videos/2026-11-25-iphone-loi-bao-nhieu/prepare.py`, `node workflows/reference-video/cinematic/scripts/render-iphone-ova.mjs` và `python videos/2026-11-25-iphone-loi-bao-nhieu/verify.py`.
- Nguồn Remotion nằm tại [iphone-ova-film.tsx](../../workflows/reference-video/cinematic/src/iphone-ova-film.tsx). Tư liệu gốc, dữ liệu đồng bộ, phụ đề, hình kiểm và bản sao của MP4 lưu trong repo.

