"""Deterministic, local-only extraction of the canonical user-supplied owl sheet."""
from pathlib import Path
import hashlib
import json
import shutil

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / 'mascot-owl-expression-sheet.png'
NAMES = [
    ('normal', 'bình thường'), ('happy', 'vui'), ('laughing', 'cười lớn'),
    ('surprised', 'ngạc nhiên'), ('questioning', 'thắc mắc'), ('idea', 'nảy ý'),
    ('worried', 'lo lắng'), ('sad', 'buồn'), ('angry', 'giận'),
    ('amazed', 'trầm trồ'), ('point-right', 'chỉ phải'), ('waving', 'vẫy chào'),
    ('point-left', 'chỉ trái'), ('point-up', 'chỉ lên'), ('shrugging', 'nhún vai'),
    ('confident', 'tự tin'), ('facepalm', 'ôm mặt'), ('dizzy', 'choáng'),
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract(rgb, bg):
    delta = rgb.astype(np.float32) - bg
    distance = np.max(np.abs(delta), axis=2)
    # Only pale pixels connected to an ROI boundary may become transparent.
    # Dark outlines isolate white eye interiors, which remain exactly opaque.
    candidate = (distance <= 90).astype(np.uint8)
    count, labels = cv2.connectedComponents(candidate, connectivity=4)
    boundary_ids = np.unique(np.concatenate((labels[0], labels[-1], labels[:, 0], labels[:, -1])))
    exterior = np.isin(labels, boundary_ids[boundary_ids != 0]) & (candidate != 0)
    # Include the one-pixel source antialias ring beyond the pale flood region.
    exterior = cv2.dilate(exterior.astype(np.uint8), np.ones((3, 3), np.uint8)) != 0
    core = cv2.erode((~exterior).astype(np.uint8), np.ones((5, 5), np.uint8)) != 0
    _, nearest = distance_transform_edt(~core, return_indices=True)
    foreground = rgb[nearest[0], nearest[1]].astype(np.float32)
    vector = foreground - bg
    alpha = np.ones(distance.shape, np.float32)
    fitted = np.sum(delta * vector, axis=2) / np.maximum(np.sum(vector * vector, axis=2), 1)
    alpha[exterior] = np.clip(fitted[exterior], 0, 1)
    alpha[exterior & (distance <= 5)] = 0
    # Recover straight RGB from the source matte, reducing pale edge fringes.
    recovered = rgb.astype(np.float32).copy()
    recovered[exterior] = foreground[exterior]
    stable = exterior & (alpha >= 0.15)
    unmatted = bg + delta / np.maximum(alpha[..., None], 0.15)
    recovered[stable] = unmatted[stable]
    out = np.concatenate((np.clip(np.rint(recovered), 0, 255).astype(np.uint8),
                          np.rint(alpha[..., None] * 255).astype(np.uint8)), axis=2)
    out[out[..., 3] == 0, :3] = 0
    protected = (~exterior) & (rgb.min(axis=2) >= 220)
    assert np.all(out[..., 3][protected] == 255)
    assert np.array_equal(out[..., :3][protected], rgb[protected])
    return Image.fromarray(out), int(protected.sum())


def main():
    before = sha(SOURCE)
    shutil.copyfile(SOURCE, ROOT / 'ORIGINAL.png')
    source = Image.open(SOURCE).convert('RGB')
    a = np.array(source)
    bg = np.median(a[:50].reshape(-1, 3), axis=0).astype(np.float32)
    entries, sprites = [], []
    for i, (slug, label) in enumerate(NAMES):
        row, col = divmod(i, 9)
        roi = [round(col * source.width / 9), 60 if row == 0 else 600,
               min(source.width, round((col + 1) * source.width / 9) + 8), 310 if row == 0 else 850]
        rgba, protected = extract(np.array(source.crop(roi)), bg)
        raw_bbox = rgba.getbbox()
        padding = 8
        bbox = [max(0, raw_bbox[0] - padding), max(0, raw_bbox[1] - padding),
                min(rgba.width, raw_bbox[2] + padding), min(rgba.height, raw_bbox[3] + padding)]
        sprite = rgba.crop(bbox)
        filename = f'{i+1:02d}-{slug}.png'
        sprite.save(ROOT / filename)
        alpha = np.array(sprite)[..., 3]
        assert alpha.max() == 255 and alpha.min() == 0
        assert not np.any(np.concatenate((alpha[0], alpha[-1], alpha[:, 0], alpha[:, -1])))
        entries.append(dict(id=slug, label_vi=label, file=filename, row=row, column=col,
                            source_roi_xyxy=roi,
                            source_crop_xyxy=[roi[0]+bbox[0], roi[1]+bbox[1], roi[0]+bbox[2], roi[1]+bbox[3]],
                            content_bbox_in_sprite_xyxy=list(sprite.getbbox()),
                            size_px=list(sprite.size), protected_light_pixels=protected,
                            transparent_pixels=int((alpha == 0).sum()),
                            partial_alpha_pixels=int(((alpha > 0) & (alpha < 255)).sum()),
                            sha256=sha(ROOT / filename)))
        sprites.append(sprite)
    font_path = Path('C:/Windows/Fonts/arial.ttf')
    font = ImageFont.truetype(str(font_path), 17)
    # Each expression appears against a checkerboard and navy to expose matte edges.
    for variant in ['checker', 'navy']:
        sheet = Image.new('RGB', (6 * 275, 3 * 285), '#eeeeea' if variant == 'checker' else '#101e36')
        for i, (sprite, entry) in enumerate(zip(sprites, entries)):
            left, top = (i % 6) * 275, (i // 6) * 285
            if variant == 'checker':
                d = ImageDraw.Draw(sheet)
                for y in range(0, 250, 12):
                    for x in range(0, 275, 12):
                        d.rectangle((left+x, top+y, min(left+x+11, left+274), min(top+y+11, top+249)),
                                    fill='#d1d2d4' if ((x//12+y//12) % 2) else '#f7f7f7')
            # Native pixel dimensions; no resampling of artwork.
            sheet.paste(sprite, (left+(275-sprite.width)//2, top+(250-sprite.height)//2), sprite)
            ImageDraw.Draw(sheet).text((left+9, top+260), f'{i+1:02d} {entry["label_vi"]}', font=font,
                                      fill='#172840' if variant == 'checker' else '#ffffff')
        sheet.save(ROOT / f'contact-sheet-{variant}.png')
    assert before == sha(SOURCE) == sha(ROOT / 'ORIGINAL.png')
    manifest = dict(version=1, source='../mascot-owl-expression-sheet.png', source_size_px=list(source.size),
                    source_sha256=before, original_copy='ORIGINAL.png', original_copy_sha256=sha(ROOT/'ORIGINAL.png'),
                    background_rgb=bg.astype(int).tolist(), coordinate_convention='[left, top, right, bottom], right/bottom exclusive; zero-based',
                    method=dict(libraries=['Pillow', 'OpenCV', 'NumPy', 'SciPy'],
                                operation='4-connected boundary background removal; enclosed light regions retained opaque',
                                boundary_candidate_max_channel_distance=90, exact_background_tolerance=5,
                                foreground_seed_erosion_px=2, alpha='least-squares color projection toward nearest eroded foreground seed',
                                antialias_ring_dilation_px=1,
                                color='straight RGBA; unmatte exterior where alpha >= 0.15, nearest foreground color below 0.15 to suppress noise',
                                crop='fixed label-free row ROIs, alpha bounding box plus up to 8px transparent padding',
                                generation='none; no AI or new artwork'),
                    contact_sheets=['contact-sheet-checker.png', 'contact-sheet-navy.png'],
                    limitations=['Native sheet artwork is approximately 120–190px high; these are not vectors or new high-resolution drawings.',
                                 'Soft lantern glow and edge alpha are estimated from a flattened background, not original authoring layers.',
                                 'Source left/right labels are preserved as supplied, without reinterpretation.',
                                 'Sprites have individual tight dimensions; use crop coordinates to align poses in a shared canvas.'],
                    sprites=entries)
    (ROOT/'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(dict(sprites=len(entries), source_unchanged=True, source_sha256=before,
                          sizes=[e['size_px'] for e in entries],
                          protected_light_pixels=[e['protected_light_pixels'] for e in entries]), indent=2))


if __name__ == '__main__':
    main()
