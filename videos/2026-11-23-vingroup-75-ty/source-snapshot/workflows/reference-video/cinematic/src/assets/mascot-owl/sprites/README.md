# Canonical owl transparent sprites

18 numbered PNGs follow the supplied sheet's reading order. `manifest.json`
maps the English IDs to the original Vietnamese expression names and records
source ROI, final crop coordinates, dimensions, hashes, and extraction settings.
Coordinates are zero-based `[left, top, right, bottom]`, with exclusive right/bottom.

`ORIGINAL.png` is a byte-for-byte copy of the user-supplied sheet; the parent
source is unchanged. Both SHA-256 values are
`d2d8fd70c82947990f7eb7e276e23e88e6fe93a9fbe24327e8df5000808688b3`.

## Method and checks

Run `python extract_sprites.py` from any working directory to reproduce.
Requires Pillow, OpenCV, NumPy and SciPy. No AI generation or upscaling.

Pale background components connected to the crop boundary are removed with
4-connectivity. Enclosed white eye regions retain their source RGB and full
opacity. A one-pixel exterior antialias ring is included in the matte; edge alpha
is estimated against nearby foreground colors. Soft lantern glow is retained.
Fixed row ROIs exclude the Vietnamese labels before alpha cropping.

The generation run verified all 18 RGBA PNGs, a fully transparent outer border,
opaque interior pixels, byte-exact preservation of protected light interiors,
and unchanged source/copy hashes. Both final contact sheets and `01-normal.png`
were inspected using `view_image`: all 18 poses, lanterns, hands/wings, feet and
expression symbols remain visible; the sprite crops contain no labels. The
Vietnamese labels in the contact sheets are QA annotations only.

## Use and limitations

- These are tightly cropped, native-resolution raster assets (approximately
  159–200px wide and 175–223px high), suitable for a small on-screen mascot.
  Enlarging them substantially will reveal the original raster/compression texture.
- The source was flattened. Glow and edge transparency are estimates, and the
  lantern halo retains some blocky source texture, especially on a dark backdrop.
  These files do not recover original vector artwork or authoring layers.
- Sprite dimensions differ. Use the source crop coordinates to register poses in
  a common canvas rather than stretching every expression to the same dimensions.
- Original left/right labels are retained exactly as supplied. No mirroring,
  new drawings, animation, voice changes, or video integration were performed.

Preview: `contact-sheet-checker.png` and `contact-sheet-navy.png`.
