"""Generate three local r02 thumbnails and SEO copy; never modify film assets.

Latest override: no logo, wordmark or channel branding in active outputs.
Uses supplied logo-free detail photography and the retained canonical owl mascot.
Run from any directory: python workflows/reference-video/vingroup_upgrade_packaging.py
"""
from pathlib import Path
import hashlib
import json
import importlib.util
import unicodedata

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[2]
BATCH = ROOT / 'videos/2026-11-23-vingroup-75-ty'
OUT = BATCH / 'r02/packaging'
BRAND = ROOT / 'workflows/reference-video/cinematic/src/assets/ova-brand-20261123'
FONT = BRAND / 'fonts/montserrat/Montserrat-Black.ttf'
ASSETS = BATCH / 'r02/assets'
SCALE = 2
W, H = 1280, 720
NAVY = '#0B1A30'
GOLD = '#F3CD5E'


def px(v):
    return round(v * SCALE)


def font(size):
    return ImageFont.truetype(str(FONT), px(size))


def cover(path, size, center=(.5, .5)):
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    return ImageOps.fit(im, tuple(px(n) for n in size), Image.Resampling.LANCZOS, centering=center).convert('RGBA')


def text(canvas, value, xy, size, fill='white', max_width=1148, stroke=3):
    value = unicodedata.normalize('NFC', value)
    draw = ImageDraw.Draw(canvas)
    while draw.textbbox((0, 0), value, font=font(size), stroke_width=px(stroke))[2] > px(max_width):
        size -= 1
        if size < 20:
            raise ValueError('Headline cannot fit')
    # Explicit ascender-aware positioning retains stacked Vietnamese diacritics.
    box = draw.textbbox((0, 0), value, font=font(size), stroke_width=px(stroke))
    x, y = px(xy[0]), px(xy[1]) - box[1]
    draw.text((x + px(2), y + px(5)), value, font=font(size), fill=(0, 0, 0, 210),
              stroke_width=px(stroke + 2), stroke_fill=(0, 0, 0, 170))
    draw.text((x, y), value, font=font(size), fill=fill,
              stroke_width=px(stroke), stroke_fill=NAVY)
    assert box[3] - box[1] + px(xy[1]) <= px(H - 12), value


def portrait(canvas, xy, height):
    owl = Image.open(BRAND / 'cu-den-canonical-transparent-tight.png').convert('RGBA')
    owl.thumbnail((px(400), px(height)), Image.Resampling.LANCZOS)
    alpha = owl.getchannel('A')
    shade = Image.new('RGBA', owl.size, (0, 0, 0, 0))
    shade.putalpha(alpha.point(lambda a: round(a * .65)))
    shade = shade.filter(ImageFilter.GaussianBlur(px(7)))
    x, y = px(xy[0]), px(xy[1])
    canvas.alpha_composite(shade, (x + px(5), y + px(7)))
    canvas.alpha_composite(owl, (x, y))


def canvas_base(city, car, variant):
    canvas = Image.new('RGBA', (px(W), px(H)), NAVY)
    # Architecture only: omit the distant entrance/shop signage in the lower source.
    city_source = ImageOps.exif_transpose(Image.open(city)).convert('RGB')
    city_source = city_source.crop((0, 0, city_source.width, round(city_source.height * .70)))
    city_im = ImageOps.fit(city_source, (px(W), px(H)), Image.Resampling.LANCZOS,
                          centering=(.43, .48)).convert('RGBA')
    city_im = ImageEnhance.Color(city_im).enhance(.85)
    canvas.alpha_composite(city_im)
    car_im = cover(car, (770, 510), (.50, .60))
    mask = Image.new('L', car_im.size)
    md = ImageDraw.Draw(mask)
    # One photographic field with a soft diagonal seam, not a stack of cards.
    md.polygon([(px(185), 0), (px(770), 0), (px(770), px(510)), (0, px(510))], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(px(5)))
    car_im.putalpha(mask)
    canvas.alpha_composite(car_im, (px(510), 0))
    tint = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    td = ImageDraw.Draw(tint)
    for y in range(px(H)):
        fraction = y / px(H)
        alpha = round(18 + 230 * min(1, max(0, (fraction - .26) / .64)) ** .82)
        td.line((0, y, px(W), y), fill=(11, 26, 48, alpha))
    canvas.alpha_composite(tint)
    # Gold top frame, fading down both edges as required by supplied examples.
    frame = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(frame)
    d.line((px(20), px(18), px(W - 20), px(18)), fill=GOLD, width=px(5))
    for y in range(18, 470):
        a = round(255 * (1 - (y - 18) / 452) ** 1.4)
        d.line((px(20), px(y), px(20), px(y + 1)), fill=(243, 205, 94, a), width=px(5))
        d.line((px(W - 20), px(y), px(W - 20), px(y + 1)), fill=(243, 205, 94, a), width=px(5))
    canvas.alpha_composite(frame)
    # Topic lettering is permitted; no logo asset or channel name is composited.
    text(canvas, 'VINGROUP', (57, 65), 37, GOLD, max_width=360, stroke=2)
    return canvas


def make_thumbnail(city, car, variant):
    canvas = canvas_base(city, car, variant)
    if variant == 1:
        portrait(canvas, (964, 335), 288)
        text(canvas, '75 TỶ', (56, 360), 137, GOLD, max_width=865, stroke=4)
        text(canvas, 'MỖI NGÀY?', (59, 516), 105, max_width=875, stroke=4)
    elif variant == 2:
        portrait(canvas, (952, 248), 280)
        text(canvas, 'LỜI Ở ĐÂU,', (58, 414), 102, max_width=920, stroke=4)
        text(canvas, 'TIỀN Ở ĐÂU?', (58, 537), 100, GOLD, max_width=1120, stroke=4)
    else:
        portrait(canvas, (954, 232), 274)
        text(canvas, 'VINGROUP', (58, 415), 107, max_width=890, stroke=4)
        text(canvas, 'XOAY TIỀN RA SAO?', (58, 542), 75, GOLD, max_width=1150, stroke=3)
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle((px(53), px(647), px(1040), px(702)), radius=px(12), fill=(11, 26, 48, 245))
    text(canvas, '6T2025 • lãi vay + phí phát hành', (71, 658), 31, GOLD,
         max_width=950, stroke=0)
    final = canvas.convert('RGB').resize((W, H), Image.Resampling.LANCZOS)
    target = OUT / f'thumbnail-{variant}.jpg'
    final.save(target, quality=96, subsampling=0, optimize=True)
    return target


def write_seo(content, used_assets, outputs):
    facts = json.loads((BATCH / 'research/claims.json').read_text(encoding='utf-8'))
    sources = {s['id']: s for s in facts['sources']}
    chapters = '\n'.join(f'- {name}: {title}' for name, title in content.CHAPTERS)
    credits = '\n'.join(f"- [{a['title']}]({a['sourceURL']}) — {a['creator']}; "
        f"[{a['license']}]({a['licenseURL']}). Thumbnail: cắt khung kiến trúc/chi tiết xe tránh logo và biển chữ, phối hai ảnh, chỉnh màu/tối, thêm chữ và linh vật. "
        f"Ảnh lịch sử theo metadata nguồn; không xác nhận hiện trạng hay hiệu quả tài chính." for a in used_assets)
    raw_credits = '\n'.join(f"- `{a['id']}`: SHA-256 ảnh nguồn `{a['hash']['raw']}`; "
                           f"ảnh fit `{a['hash']['derivative']}`." for a in used_assets)
    urls = '\n'.join(f"- [{label}]({sources[key]['url']}) — {period}; {assurance}." for key, label, period, assurance in [
        ('6M2025-reviewed', 'Báo cáo hợp nhất 6T2025', '01/01–30/06/2025', 'đã soát xét, 29/08/2025'),
        ('FY2025-audited', 'Báo cáo hợp nhất năm 2025', '01/01–31/12/2025', 'đã kiểm toán, 25/03/2026'),
        ('9M2026-consolidated', 'Báo cáo hợp nhất quý III/2026', 'lũy kế 01/01–30/09/2026', 'báo cáo quý, không có báo cáo soát xét độc lập kèm theo trong file này')])
    hashes = '\n'.join(f'- `{p.name}`: SHA-256 `{hashlib.sha256(p.read_bytes()).hexdigest()}`.' for p in outputs)
    text = f'''# Vingroup r02 — tiêu đề, mô tả và thumbnail

Bản đóng gói local, chưa đăng. Viết riêng từ nội dung `vingroup_upgrade_content.py` và script r02; không chép lời kênh tham khảo. Không sửa kịch bản hay timeline. Ba phương án chưa phải lựa chọn đã được người dùng duyệt.

## Yêu cầu mới nhất — không logo

Theo chỉ thị trực tiếp mới nhất ngày 23/11/2026, ba thumbnail hiện hành không có logo, wordmark, tên kênh hay watermark. Đã bỏ logo OVA chèn thêm và thay ảnh xe nguyên mặt bằng `vinfast-vfe34-logo-free-detail.jpg` do parent chuẩn bị: chỉ chi tiết đèn/thân xe, không huy hiệu V, chữ mẫu xe hay biển hiệu hậu cảnh. Ảnh Times City lấy phần kiến trúc phía trên, bỏ khu biển chữ lối vào. Giữ linh vật Cú Đèn theo yêu cầu riêng; chữ VINGROUP là tên chủ đề, không phải logo đồ họa. Chỉ thị này thay thế yêu cầu logo của brief cũ.

Ba thumbnail có logo trước đó và SEO cũ được giữ nguyên byte trong `legacy-logo-preview/`, chỉ để lưu lịch sử, không phải đầu ra đang dùng. Không sửa ảnh nguồn gốc hay phim trong tác vụ này.

## Tiêu đề đề xuất

1. Vingroup: gần 76 tỷ/ngày là khoản gì? Đọc dòng tiền 6T2025
2. Vingroup có lãi, tiền đến từ đâu? Lần theo báo cáo 6T2025
3. Vingroup xoay tiền ra sao? Chi phí lãi vay, tiền thực trả và lịch nợ

Ghép gợi ý: tiêu đề 1 với thumbnail-1; tiêu đề 2 với thumbnail-2; tiêu đề 3 với thumbnail-3. Chữ “75 TỶ” trên thumbnail 1 là nhãn vấn đề cần giải thích, có dấu hỏi và qualifier nằm ngay trong ảnh. Phép tính chính xác cho chi phí lãi vay **cộng phí phát hành** là 75,782 tỷ/ngày, nên mô tả và tiêu đề đề xuất dùng gần 76, không gọi đó là tiền lãi trả mỗi ngày.

## Mô tả video — bản dán đề xuất

Một con số hàng chục tỷ mỗi ngày chưa cho biết tiền đang về từ đâu và phải trả vào lúc nào. Trong báo cáo hợp nhất đã soát xét sáu tháng đầu năm 2025 của Vingroup, chi phí lãi vay cộng phí phát hành là 13.716,558 tỷ đồng. Chia đều 181 ngày, bình quân khoảng 75,8 tỷ đồng/ngày. Còn tiền lãi vay đã thanh toán trong cùng kỳ là 12.085,142 tỷ đồng, tương đương khoảng 66,8 tỷ đồng/ngày.

Cùng Cú Đèn lần theo ba câu hỏi: khoản nào tạo ra lợi nhuận, hoạt động nào đưa tiền về, và lịch thu tiền có gặp lịch trả nghĩa vụ? Video phân biệt chi phí ghi nhận với tiền đã trả; đọc nguồn lợi nhuận, dòng kinh doanh, đầu tư, vay mới và trả gốc; rồi nối chúng thành cây cầu tiền đầu kỳ–cuối kỳ.

Phạm vi chính là **báo cáo hợp nhất 6T2025**, không riêng VinFast và không phải số tiền bị trừ mỗi sáng. Phần cuối nhắc đã có báo cáo quý III/2026; khác kỳ và cách trình bày nên cần đọc riêng. Ví dụ về công trình, hóa đơn và hai lịch hẹn chỉ minh họa cơ chế. Các dòng tổng hợp không chỉ ra khoản vay nào tài trợ dự án nào hoặc đồng tiền nào trả từng kỳ lãi.

Nội dung mang tính chia sẻ góc nhìn, không phải lời khuyên đầu tư. Bạn muốn đọc tiếp nguồn lợi nhuận hay lịch trả nợ? Để lại câu hỏi ở phần bình luận.

### Nguồn tài chính chính thức

{urls}

Mốc tra cứu nguồn: 23/11/2026. 6T2025: PDF trang 13 (in 10) kết quả kinh doanh; trang 15–16 (in 12–13) dòng tiền; trang 51 (in 48) vốn hóa chi phí đi vay; trang 83 (in 80) tách lãi và phí phát hành. Bản nguồn, đơn vị và phép tính được lưu trong research/FACTS.md và claims.json của batch.

## Chương — chờ thời gian bản xuất cuối

**Chưa có timestamp đã kiểm từ bản xuất r02 cuối.** Chỉ có thứ tự chủ đề dưới đây; bổ sung mốc sau khi đối chiếu exact take/timeline và MP4 cuối. Không dán danh sách này thành chapter có giờ giả.

{chapters}

## Từ khóa đề xuất

Vingroup, dòng tiền Vingroup, báo cáo tài chính Vingroup, chi phí lãi vay, phí phát hành, tiền lãi đã trả, lợi nhuận và dòng tiền, vốn hóa chi phí đi vay, báo cáo hợp nhất 6T2025, vay mới và trả nợ gốc

Hashtag: #Vingroup #DongTien #BaoCaoTaiChinh

## Hình ảnh, stock và ghi công

Hai ảnh doanh nghiệp dùng trong **ba thumbnail này**:

{credits}

Nguồn đã tải là các rendition 1920px của Wikimedia Commons, không gọi là ảnh gốc full-resolution. Các phần ảnh đã biến đổi tiếp tục theo CC BY-SA 4.0; giữ tác giả, link nguồn, link license và thông tin thay đổi cùng bản phân phối thumbnail. Cú và chữ là các thành phần riêng; không tự tuyên bố quyền cấp phép lại linh vật do người dùng cung cấp. Không ngụ ý doanh nghiệp hay người xuất hiện trong ảnh bảo trợ video.

Video r02 có stock bối cảnh trong `r02/assets/manifest.json`. Stock công trường, nhà máy, người dùng hoặc tiền là hình minh họa, không tự gán thành cơ sở/khách hàng/giao dịch của Vingroup. Credit cuối của **phim** phải lấy đúng những asset thực sự xuất hiện trong timeline cuối; danh sách chuẩn bị sẵn không đồng nghĩa toàn bộ đã dùng. Xem tác giả, nguồn, giấy phép và giới hạn theo từng asset trong manifest. Không khẳng định đã hoàn tất credit phim ở bước packaging này.

Nhạc/effects đã chuẩn bị có hồ sơ `audio/SOUND-SOURCES.md` và `audio/asset-manifest.json`: Mixkit 419 Arulo, 723 Lily J, 634 Eugenio Mininni; whoosh qubodup 60013, hai interface sounds Kenney CC0. Chỉ đưa credit các file thực sự dùng trong mix cuối. Nhạc provider giữ local, không commit hay phân phối dưới dạng nhạc rời. Asset prep không phải bằng chứng đã mix/đã nghe kiểm.

## Linh vật và thông tin AI

Cú Đèn dùng đúng cutout canonical do người dùng cung cấp. Không tải hay ghép asset logo OVA; không chèn tên kênh hoặc watermark. Font tiêu đề Montserrat Black bundle theo SIL Open Font License, xem `fonts/montserrat/OFL.txt`. Không dùng tên/logo/nhân vật/media của các kênh đã nghiên cứu trong thumbnail này.

Quy trình r02 sử dụng hỗ trợ AI để nghiên cứu/biên tập và giọng tổng hợp local preset OVA6. Ảnh Times City và VinFast ở thumbnail là ảnh chụp có nguồn; chữ, khung và ghép ảnh được dựng bằng Pillow, không sinh ảnh doanh nghiệp bằng AI. Giọng dẫn/nhân vật minh họa không đại diện phát ngôn của Vingroup. Đây là bản ghi sự thật về công cụ dùng trong dự án, không tự xác nhận lựa chọn disclosure của nền tảng hay tình trạng phát hành.

## Hồ sơ đầu ra và kiểm tra

Mỗi JPEG 1280×720, sRGB/RGB, quality 96, chroma subsampling 0; dựng ở 2× rồi thu về để giảm răng cưa. Qualifier có ngay trong từng JPEG: “6T2025 • lãi vay + phí phát hành”. Không dùng đồ thị chứng khoán giả, thông điệp hoảng loạn hay khẳng định mua/bán.

{hashes}

{raw_credits}

Các hash phục vụ đối chiếu đầu ra; khả năng đọc dấu Việt và bố cục cần kiểm trực tiếp ảnh JPEG thực tế. Không có phép đo CTR, A/B test hoặc khẳng định chất lượng phát hành từ bước sinh file.
'''
    (OUT / 'SEO.md').write_text(text, encoding='utf-8')


def main():
    # Read the active brief and original revised content as dependencies only.
    (ROOT / 'workflows/reference-video/OVA_PROJECT_PROMPT.md').read_text(encoding='utf-8')
    (BATCH / 'r02/script.txt').read_text(encoding='utf-8')
    spec = importlib.util.spec_from_file_location('packaging_content', Path(__file__).with_name('vingroup_upgrade_content.py'))
    content = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(content)
    manifest = json.loads((ASSETS / 'manifest.json').read_text(encoding='utf-8'))
    assets = {a['id']: a for a in manifest['assets']}
    used = [assets['vingroup-times-city'], assets['vinfast-vfe34']]
    for asset in used:
        path = ASSETS / asset['derivativePath']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == asset['hash']['derivative']
    # Confirm font has every glyph required by the title/qualifier before rendering.
    from fontTools.ttLib import TTFont
    glyphs = TTFont(FONT).getBestCmap()
    sample = '75 TỶ MỖI NGÀY? LỜI Ở ĐÂU, TIỀN Ở ĐÂU? VINGROUP XOAY TIỀN RA SAO? 6T2025 • lãi vay + phí phát hành'
    assert not {c for c in sample if ord(c) not in glyphs}, 'Missing Vietnamese glyphs'
    OUT.mkdir(parents=True, exist_ok=True)
    car_detail = ASSETS / 'derivatives/vinfast-vfe34-logo-free-detail.jpg'
    assert car_detail.exists(), 'Parent-supplied logo-free detail is required; no full-front fallback'
    outputs = [make_thumbnail(ASSETS / used[0]['derivativePath'], car_detail, n)
               for n in (1, 2, 3)]
    for path in outputs:
        with Image.open(path) as im:
            assert im.size == (W, H) and im.mode == 'RGB'
    write_seo(content, used, outputs)
    for path in [*outputs, OUT / 'SEO.md']:
        print(path.relative_to(ROOT), path.stat().st_size)


if __name__ == '__main__':
    main()
