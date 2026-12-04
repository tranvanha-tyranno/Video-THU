# Apple FY2026 evidence renderer

Import the named or default export `IPhoneLongEvidence` from `iphone-long-evidence.tsx` and place it inside the parent 1920×1080 SVG. Use the parent’s `Baloo` and `Be` font faces and set Remotion’s public directory to the long episode’s `public` directory. The renderer uses `staticFile('evidence/...')`. The parent composites Cú Đèn and the OVA logo above it.

```tsx
<IPhoneLongEvidence kind="revenue" frame={frame} cues={[revenueFigureFrame]} />
```

Use scene-local frame numbers at 30 fps. The whole page appears at scene entry. The first cue starts the cell or line highlight and the nearby excerpt settles by cue + 19 frames. With an empty cue array the reveal starts at frame 0. For `costs`, pass just the operating-expense cue when the narration reads the 75,539 figure. Two ascending cues put total gross margin first and switch to total operating expenses at the second cue.

| Kind | Printed page / PDF page, 1-based | Location and FY2026 figure |
| --- | --- | --- |
| `revenue` | 26 / 29 | Products and Services Performance, iPhone row, 2026 column. 254,098 million USD in net sales. |
| `margin` | 27 / 30 | Gross Margin, Gross margin percentage subsection, Products row, 2026 column. 39.3%. |
| `channel` | 2 / 5 | Markets and Distribution, final line. Approximately 60% of Apple's total net sales came through indirect distribution channels. The excerpt retains the preceding line with the year. |
| `costs` | 27 / 30 | Operating Expenses, Total operating expenses row, 2026 column. 75,539 million USD. With two cues, the preceding beat uses the separate Total gross margin row of the same page, 233,602 million USD. |
| `services` | 27 / 30 | Gross Margin, Gross margin percentage subsection, Services row, 2026 column. 76.2%. The excerpt retains the Services gross margin numerator of 93,943 million USD in the top half of the table. |

Source is `../originals/apple-2026-10k.pdf`, SHA-256 `f9a3e5b32cb7cbf2c44dc2faadc0edc9946ff0189499a2a543e6eaec2158bf5e`. The three PNGs are unretouched full-page PyMuPDF rasters from `get_pixmap(matrix=fitz.Matrix(3, 3), alpha=False, annots=False)`. Each is 1836×2376. The excerpt uses the same raster in a second SVG viewport. The target rectangles use PDF points with the origin at top left.

The module passed the targeted TypeScript check. Chromium stills were inspected at 1920×1080 for the five variants and at 432×243 for the five variants, both costs states, and the revenue entry and reveal. The localized labels remain readable at 432×243. The source table and quote are intended for full-size inspection.
