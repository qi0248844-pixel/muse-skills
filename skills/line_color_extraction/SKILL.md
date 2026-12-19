# Extract Line Art and Color Draft by Pixel Processing

## When to use
Use when the user asks to 提线稿 (extract line art) or 提色稿 (extract a
color-only draft: remove the line work entirely, keep only color shapes)
from a flat-color character sheet or still, and fidelity to the source
matters. AI regeneration drifts faces, headwear and patterns; this skill
derives both sheets from the source pixels instead.

Definitions (user-locked): 线稿 = clean black lines only, no color or grey
fills. 色稿 / 提色稿 = line work removed entirely; every form is carried by
color boundaries, with pattern and facial detail restored as color shapes.

## Method (v20, verified on the Han Wudi three-view sheet 2026-12-18)
Script: `scripts/extract_line_color.py` (paths/palette are set for the
Han Wudi sheet; adjust SRC/OUT/PALETTE per sheet). Run with
`~/workspace/.venv-img/bin/python`.

Do NOT use region-partition fills (stroke+edge partitions + median fill):
the partition mask eats thin gold trim, crown boards and bead strings,
producing broken dotted trim and lost beads (v7-v10 failure).

Instead:
1. Upscale 3x (Lanczos), bilateral-filter x3 to flatten JPEG noise.
2. Per-pixel palette quantization in Lab (L weight 0.75 so skin/robe
   shading stays one color). Palette sampled from the sheet, aligned to
   the locked palette family; keep it small (cream, skin, ink, robe, red,
   gold, board brown). Background cream and inner white may share one entry.
3. Spatial cleanup: mode filter 5x1 + 3x2, small-component absorption.
   Gentler filtering preserves belt/cuff pattern gaps.
4. Color draft refinement:
   - Fold streaks (INK/BROWN inside robe/red, away from gold, garment-
     majority neighborhood; pixel pass x2 + thin-component pass) are line
     art -> reassign to garment color. Pattern detail sits next to gold
     and survives.
   - Ink detail inside gold -> repaint brown (belt medallion cross, cloud
     swirls, cuff squiggle, crown emblem lines).
   - Hair mass unified to ink (hair pixels often quantize to robe; find
     hair as dark INK|ROBE components separate from the robe body).
5. Line art = quantization label boundaries (dilated 1) + cleaned ink
   stroke mask (hysteresis + blackhat; large-kernel blackhat pass inside
   garments for faint fold lines) + Canny detail in the crown band.
   Fold-line gaps are bridged by skeleton-endpoint pairing with tangent
   alignment and blackhat evidence along the bridge path.
6. Interior hair strands are soft shading strokes in these sheets;
   extracting them produces scribble. Keep hairline/outline only and
   disclose; offer drawn part lines as a separate step.

Outputs: `<prefix>-lineart.png` (black on white),
`<prefix>-lineart-transparent.png` (RGBA), `<prefix>-coloronly.png`,
all at 3x source size.

## Check before delivering
- Side-by-side crops (source | line | color) at face/crown, belt, cuff,
  center trim, hem, back hair; inspect visually, iterate on defects.
- Trim strips continuous, bead strings complete, crown board present,
  belt medallion + pattern readable, face one skin color with features,
  no fold streaks left in the color draft, no stray marks in line art.
- Name remaining caveats honestly (belt motif density, hair strands,
  partial fold lines, emblem simplification).

## Environment
Python venv at `~/workspace/.venv-img` with opencv-python-headless, scipy,
pillow, numpy. Recreate with `python3 -m venv ~/workspace/.venv-img` then
pip install those packages if the venv is gone.
