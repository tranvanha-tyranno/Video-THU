"""Choose non-overlapping intervals only after inspecting each 4-second sample sheet."""
from pathlib import Path
import json
import cv2
import numpy as np

BASE = Path(__file__).parent
WINDOWS = [
    ("enduro", "bike-line", "cycling", 18, 33, "Camera rolls down the winding singletrack, trees then open hillside.", "upper left, leave middle of path and tyre visible"),
    ("enduro", "bike-hands", "cycling", 63, 76, "Front wheel and hands on handlebar as the rider steers round uneven rocks.", "upper left, keep hands and handlebars clear"),
    ("enduro", "bike-ridge", "cycling", 98, 117, "Camera follows narrow stony bends along open ridgeline.", "upper left, preserve wheel and route"),
    ("underwater", "reef-approach", "underwater", 3, 24, "Camera glides between reef outcrops below the surface.", "upper right, leave coral formation visible"),
    ("underwater", "reef-close", "underwater", 33, 49, "Camera moves past brain coral then opens into clear water.", "upper right, preserve lower left foreground"),
    ("underwater", "reef-follow", "underwater", 52, 72, "Camera follows textured rocky reef and coral growth.", "upper right in water; leave foreground untouched"),
    ("kite", "board-spray", "kite", 16, 30, "Line-mounted GoPro swings around kitesurfer riding board across water.", "upper left, keep athlete and line visible"),
    ("kite", "board-turn", "kite", 32, 45, "Kiteboarder turns, leaving a visible wake behind the board.", "upper left, leave wake and board unobstructed"),
    ("kite", "board-wake", "kite", 56, 68, "Rider seen from up the line; board cuts a streak of foam.", "upper left, reserve the center and right for line and board"),
    ("karma", "aerial-rise", "drone", 12, 21.5, "View from the actual Karma flight lifts off the sand toward sea horizon.", "upper left in open sky, keep beach/sea boundary"),
    ("karma", "aerial-shore", "drone", 23, 30, "Karma looks straight down at surf and sand.", "upper left over open water, keep diagonal shoreline"),
    ("karma", "aerial-travel", "drone", 44, 62, "Genuine Karma aerial moving along the length of the beach.", "upper left in empty area, do not cover the beach perspective"),
]

records = []
for source, id_, kind, start, end, action, placement in WINDOWS:
    m = json.loads((BASE/f"{source}.json").read_text(encoding="utf8"))
    records.append(dict(id=id_, kind=kind,start=start,end=end,action=action,placement=placement,
                        **{k:m[k] for k in ["file","credit","url","license","license_url","title"]}))
(BASE/"footage.json").write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding="utf8")

# Preserve the complete photograph; only remove the lower-right brand imprint.
photo = cv2.imread(str(BASE/"film-hero.jpg"))
photo = cv2.resize(photo,(1600,1200),interpolation=cv2.INTER_AREA)
mask = np.zeros(photo.shape[:2],np.uint8)
cv2.fillPoly(mask,[np.int32([[912,809],[945,801],[1099,798],[1113,828],[1155,860],[1158,917],[1029,920],[1008,909],[920,916],[901,896]])],255)
clean = cv2.inpaint(photo,mask,13,cv2.INPAINT_TELEA)
cv2.imwrite(str(BASE/"film-hero-display.jpg"),clean,[cv2.IMWRITE_JPEG_QUALITY,95])
cv2.imwrite(str(BASE/"film-hero-display-preview.jpg"),cv2.resize(clean,(800,600)))

lines = ["# GoPro: tư liệu hình ảnh", "", "Các trích đoạn video dùng hình, bỏ âm gốc; cắt theo lời và ghép đồ họa OVA. Không có sự bảo trợ của tác giả. Các đoạn bay là góc nhìn từ chiếc Karma, không phải một vụ tai nạn. Phim thể thao dưới đây không ghi lại ngày thành lập hãng hay các sự kiện tài chính.",""]
for source in ["enduro","underwater","kite","karma","film-hero"]:
    m = json.loads((BASE/f"{source}.json").read_text(encoding="utf8"))
    lines.append(f"- [{m['title']}]({m['url']}) · {m['credit']} · [{m['license']}]({m['license_url']}).")
lines += ["", "Ảnh sản phẩm là **HERO đời dùng phim**, không phải mẫu quay video kỹ thuật số hay camera đã quay những cảnh này. Ảnh hiển thị giữ nguyên toàn khung và tỉ lệ, giảm kích thước, loại chữ nhận diện ở góc dưới phải của thân máy. Riêng ảnh phái sinh này cũng cung cấp theo CC BY-SA 3.0. Bản gốc được giữ riêng.", "", "Nguồn GoPro cho chuỗi dưới nước dựa trên phân loại của Wikimedia Commons; không xác định đời máy. Tên và mô tả của tác giả xác định GoPro đối với các nguồn còn lại. Thời gian nguồn dùng trong từng lựa chọn ở footage.json. Khi chia sẻ video, phải giữ bảng ghi công cùng video hoặc đưa đường dẫn tới bảng trong phần mô tả.", ""]
(BASE/"CREDITS.md").write_text("\n".join(lines),encoding="utf8")
print("selected",len(records),"windows:",sum(r["end"]-r["start"] for r in records),"nonoverlapping seconds")
