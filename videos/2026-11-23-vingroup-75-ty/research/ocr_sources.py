from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import fitz

ROOT = Path(__file__).resolve().parent

def extract(job):
    name, number = job
    out = ROOT / (name + '-ocr')
    out.mkdir(exist_ok=True)
    target = out / f'{number:03d}.txt'
    if target.exists() and target.stat().st_size:
        return name, number
    doc = fitz.open(ROOT / (name + '.pdf'))
    page = doc[number - 1]
    # Rasterize with the source rotation applied, then OCR an upright temporary PDF.
    pix = page.get_pixmap(dpi=180)
    upright = fitz.open()
    dest = upright.new_page(width=page.rect.width, height=page.rect.height)
    dest.insert_image(dest.rect, pixmap=pix)
    tp = dest.get_textpage_ocr(language='vie+eng', dpi=180,
                             tessdata=str(ROOT / 'tessdata'), full=True)
    target.write_text(dest.get_text(textpage=tp, sort=True), encoding='utf-8')
    return name, number

if __name__ == '__main__':
    import sys
    jobs = []
    for name in sys.argv[1:]:
        doc = fitz.open(ROOT / (name + '.pdf'))
        jobs.extend((name, n) for n in range(1, len(doc) + 1))
    with ProcessPoolExecutor(max_workers=6) as pool:
        for count, future in enumerate(as_completed(pool.submit(extract, job) for job in jobs), 1):
            result = future.result()
            if count % 15 == 0:
                print(count, '/', len(jobs), result, flush=True)
    for name in sys.argv[1:]:
        out = ROOT / (name + '-ocr')
        (ROOT / (name + '.ocr.txt')).write_text('\n'.join(
            f'\n=== PDF PAGE {p.stem} ===\n{p.read_text(encoding="utf-8")}'
            for p in sorted(out.glob('*.txt'))), encoding='utf-8')
