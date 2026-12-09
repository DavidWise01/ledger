# H1 · gallery self-check audit · 2026-12-09

Question: does each page's self-check read the **finished painted pixels**, or only the plan the code meant to paint?

Grades
- PAINT: the check reads the canvas pixels after painting. A painting bug would be caught.
- MODEL: the check verifies the geometry or maths the painter used, correctly, but not what landed on the canvas.
  A drawing bug (wrong colour, clipped shape, an off-by-one in the paint loop) would pass.
- COUNT: the check only reports a count or parameter the code itself chose, or a "plausible range". Close to tautological.

Every page also has the seed checks (same seed → identical canvas, new seed → different canvas). Those compare real canvas
pixels (toDataURL), so they're PAINT-level for *repeatability*. They say nothing about *correctness*. The grades below cover correctness only.

| page | what its correctness check reads | grade | known-bad can fail? |
|---|---|---|---|
| chalkboard-grain-truck | bushels/pounds maths vs Node | MODEL | none for the drawing |
| sampler-icehouse | stitch count "plausible" | COUNT | no |
| knotwork-mailbox | the over/under list the weaver built | MODEL | yes (flipped crossing) |
| stipple-canoe | dot count in range | COUNT | no |
| stained-glass-water-tower | rasterised shape ids vs cell ids (sampled) | MODEL, half-raster | partly |
| linocut-radio | red-plate offset variables | COUNT | no |
| marbling-bobber | polygon area before and after a drop | MODEL | yes (wrong drop rule) |
| riso-ferris-wheel | car hang angles from the code | MODEL | yes (cars swung 0.4 rad) |
| op-art-einstein-rosen | ring spacing and slope arrays | MODEL | yes (log funnel) |
| watercolour-two-ships | standing-wave fit variables | MODEL | yes (2.5 half-waves) |
| sumi-e-moon-over-ur | moon phase and seal read from pixels | PAINT | yes (one wedge erased) |
| cylinder-seal-river-road | repeat stride read from clay pixels | PAINT | yes (hand-drawn copies) |
| cyanotype-fern | test-strip darkness read from pixels, τ fitted | PAINT | yes (linear darkening) |

Totals: PAINT 3 · MODEL 7 · COUNT 3 (sampler, stipple, linocut).

The MODEL checks are honest about what they check: the maths is real and their known-bads can fail. They just stop one step short of the canvas.
The three COUNT checks are the real H1 problem: they can't fail.

Fix order (pages stay frozen; the fixes arrive as appended tests that read the canvas from outside):
1. linocut: measure the red plate's offset by cross-correlating the red and black layers in the pixels.
2. stipple: count dark blobs in the pixels and compare with the dot list.
3. sampler: count stitch-coloured cells in the pixels.
Then the MODEL pages, starting with riso (read each car's bounding box below its pin).

## Update · 2026-12-09 (appended)

COUNT → PAINT for linocut, stipple and sampler, via `tests/gallery_h1_pixels_test.py` (8/8, each with a paint-removing known-bad).
New totals: PAINT 7 (incl. deco-lake-limited) · MODEL 7 · COUNT 0.
The stipple known-bad leaves 5% of dots unpainted, but only ~3% register missing: neighbouring dots overlap the gap. The threshold (98%) sits between.
Next: MODEL → PAINT, starting with riso.

## Update 2 · 2026-12-09 (appended)

riso: MODEL → PAINT (layer), via `tests/gallery_h1_riso_test.py`. It reads the ink layer as painted, before the grain-and-offset print step;
the final print adds grain, which the outline reader can't see through. 15 of 288 cars are overlapped in their ink and left unread.
mosaic-heron added as PAINT. Totals: PAINT 9 · MODEL 6 · COUNT 0. Next: watercolour, op art, marbling, knotwork, glass, chalkboard.

## Update 3 · 2026-12-09 (appended)

watercolour: MODEL → PAINT. riso: PAINT (layer) → PAINT (final print). contour-island-survey added as PAINT.
Totals: PAINT 11 · MODEL 5 (op art, marbling, knotwork, glass, chalkboard) · COUNT 0.

## Update 4 · 2026-12-09 (appended)

op art: MODEL → PAINT (outer rings; inner rings unread, behind the far sheet). papercut-lighthouse and engraving-lightning-rod (other session) counted as PAINT.
Totals: PAINT 14 · MODEL 4 (marbling, knotwork, glass, chalkboard) · COUNT 0.

## Update 5 · 2026-12-09 (appended)

marbling: MODEL → PAINT. pixel-ice-village added as PAINT. The other session's neon and batik (v0+20, v0+21) report pixel checks of their own.
Totals among the pages graded here: PAINT 16 · MODEL 3 (knotwork, glass, chalkboard) · COUNT 0.

## Update 6 · 2026-12-09 (appended)

knotwork, stained glass, chalkboard: MODEL → PAINT. ukiyoe-snow-bridge added as PAINT.
Totals among the pages graded here: PAINT 20 · MODEL 0 · COUNT 0. H1 closed for these pages.
