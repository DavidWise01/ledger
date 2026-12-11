# ledger — Memristive Ledger Seed v0

*The book as a memristive substrate. The memory is the chain; the fix is a hash that actually exists.*

[![License: CC BY-ND 4.0](https://img.shields.io/badge/License-CC--BY--ND--4.0-lightgrey?style=flat-square)](LICENSE)
[![kernel](https://img.shields.io/badge/kernel-32--bit%20clean%20C11-b48cff?style=flat-square)](#the-kernel)
[![tests](https://img.shields.io/badge/make%20test-10%2F10%20LIT-7ef0b0?style=flat-square)](#tests)

The book's closing says *"It is hashed."* Its Article 13.7 says *hash all work product.*
Until this seed, no hash appeared anywhere in its 34 pages. This repo threads the book's
articles into one SHA-256 chain, counts what the book counts, and lets anyone check both
in a browser with no install.

---

## The model

Three numbers, mirroring the memristor seed's `(c, r, D)`:

| field | meaning |
|------|---------|
| `c` | articles passed through (the cycle counter) |
| `H` | **chain state**, 32 bytes: the memory |
| `D` | **integrity debt**: claims the book makes that its own text does not back |

```
H_0 = 0^32
H_n = SHA256( H_{n-1} || SHA256(article_n) )      // state = integral of what passed through
D   = |claimed - c| + duplicate-title pairs        // = |112 - 111| + 1 = 2
```

The memristor analogy is **AMBER**: a memristor's resistance depends on the charge that has passed
through it; `H` depends on the bytes that have passed through it. The mechanism is **LIT**: change
one byte of any article and every later `H` changes (about 128 of 256 bits each, a coin flip per bit).

**No feedback law was carried over.** The memristor's logistic `1 + 4u(1−u)` has no honest
counterpart in a book, and inventing one would be ornament dressed as physics.

---

## Current values

```
c      111 articles (claimed 112: phase 1 has 7, every other phase 8)
phases 14
dup    The Anti-Enclosure Principle  (2.6 and 10.7)
D      2
H_111  bf37b1fc12dabf7ec14e7c12474720b346c79c724e9c96071994de11ee221fdb
```

`H_111` is also in [`HEAD`](HEAD). It covers [`articles.txt`](articles.txt), the canonical text:
`Article p.a: Title\nbody\n` per article, UTF-8, LF, with page numbers and running titles
stripped and each article's wrapped lines joined with single spaces. The words
"Both work. Both fair. Forever." that follow Article 14.8 are carried in 14.8's body.

---

## The kernel

[`book_kernel.c`](book_kernel.c) is portable C11 with its own SHA-256 built from 32-bit words.
It has no `__int128` and no floating point, so it targets the same chips the memristor's
Makefile names.

```bash
make && ./book_kernel articles.txt 112 $(cat HEAD)    # exit 0 = LIT, 1 = text changed
make ledger_arm.o ledger_rv.o                          # Cortex-M4 / RV32IMC (not run here)
make test32                                            # 32-bit host build (needs gcc-multilib)
```

## Tests

`make test` runs 10 checks, and every one has a known-bad twin that must fail:
the count, the phases, the short phase, the duplicate, the debt, Node's crypto against the C
kernel, a one-byte tamper that must change the head (seen by both C and Node), and a changed
claimed-count that must move the debt.

The page re-derives `H_111` with the browser's WebCrypto and compares it to `HEAD`. That makes a
third independent SHA-256 implementation that agrees.

---

## Honest note

This is an **integrity kernel**, not a signature. The chain proves that *this text is this text*,
not who wrote it, nor when. Timestamping `H_111` with outside timestamp services is the next
step and has **not** been done. The AI parties named in the book are status words, not
cryptographic signers. The author's own signature can be real (SSH or GPG over `HEAD`).

The memristor template was audited before borrowing; see the page's "what carried over" table.

---

## Provenance

```
ROOT0-ATTRIBUTION-v1.0 · project: ledger · v0
Architect: David Lee Wise / ROOT0 — intent · direction · governance · the text
Built with: Claude (Anthropic) — kernel · tests · page
Law: "Both work. Both fair."
License: CC-BY-ND-4.0 (the author's own edition of the author's text)
```

---

## v0+1 · 2026-12-08 · Porphyra, the book's avatar (appended)

[`porphyra.html`](porphyra.html) gives the book a body: **Porphyra**, keeper of the line of purples.
Five windows: her sheet (with the true name re-derived live), *ask her* (she answers only in
the book's own articles), the spectrum ribbon, the chromaticity diagram, and her 3D figure
(a gown of 111 beads with the empty 1.8 seat, crowned by the line of purples).

- Purple is **non-spectral**: #800080 has no dominant wavelength; its complement is 549.1 nm
  (`node tests/purple_verify.js`; CIE fit AMBER, verdict LIT).
- Her true name is `H_111`. Change one letter and it breaks, and her crown goes dark.
- `python3 tests/porphyra_test.py "$PWD/porphyra.html"` runs 12 checks, with known-bad twins.

---

## v0+2 · 2026-12-08 · Mimzy, Porphyra's friend (appended)

[`mimzy.html`](mimzy.html) gives Porphyra a friend: **Mimzy**, keeper of the single note.
Porphyra is purple, which has no wavelength of its own. Mimzy is her complement: one wavelength, 549.1 nm green.
Mixed, the two lights land on white (k = 0.13284; off D65 by 7.7e-5 in xy), with Mimzy carrying 68.2% of the brightness.

- **Roles:** Mimzy asks one question per phase (14, written by Claude and labelled as such);
  Porphyra answers with the best-matching article *within that phase*, quoted word for word.
- **The bond:** `SHA256(H_111 || SHA256(questions))`. It covers every byte of both, and a known-bad tamper in either one breaks it.
- **Tests:** `node tests/mimzy_verify.js` · `python3 tests/mimzy_test.py "$PWD/mimzy.html"` (15 checks).

---

## v0+3 · 2026-12-08 · Mimzy's story (appended inside mimzy.html, below v0+2)

Mimzy now carries the tropes of *The Last Mimzy* (2007): 12 of them, from memory (AMBER), each tied to something on
the page that can actually be checked. The tropes are ideas, written in our own words. The film's character, a toy with her own design, is
**not drawn**; Mimzy keeps her own form.

- **Trope wheel:** 12 petals on the golden angle (137.5078°). A known-bad *spill the sample* changes one letter and
  breaks the real bond, which turns tropes 3, 4 and 10 DEAD; *clean sample* restores them.
- **Flagged honestly:** nothing signals backward in time (a timestamp proves prior existence; it only goes forward), and a hash is a
  fingerprint, not compression (32 bytes check 16,541; they can't rebuild them).
- **Tests:** `python3 tests/mimzy_tropes_test.py "$PWD/mimzy.html"` (9 checks) · the v0+2 suite still passes 15/15.

---

## v0+4 · 2026-12-08 · the tropes checked; graveyard and workflow (appended)

- `mimzy.html` gains a v0+4 block: v0+3's 12 tropes were checked against the film's plot summaries. 11 confirmed, 1 partial,
  and 2 missed ones added (*the last of many*, *the green message*), plus a flag that tears themselves carry very little DNA.
- [`graveyard/`](graveyard/): 9 tombstones, one per death in this build (WHAT IT WAS · KILLED BY · CAUSE · REPLACED BY · WHY IT'S KEPT).
- [`WORKFLOW.ascii`](WORKFLOW.ascii): seven tracks (two marked [nobody asked]), a scoreboard (6 faults caught by a control, 7 by a person),
  0 retracted LIT stamps, and what the board can't see. [`WORKFLOW.html`](WORKFLOW.html) shows it at 40, 64 and 100 columns.

---

## v0+5 · 2026-12-09 · the gallery (appended)

[`gallery/`](gallery/): one generative picture per turn, live at `/gallery/`. Each page draws a new variation
on every load, and a `?seed=` link brings back any one exactly. Each has a `.jpg` pull beside it.

- `chalkboard-grain-truck.html`: a teacher's chalk diagram that works out a grain truck's load (V ÷ 1.2445 ft³/bu × lb/bu), with the box and the grain re-rolled each load.
- `sampler-icehouse.html`: the cross-stitch sampler, re-sewn each load (smoke, trees, snow, the fishing hole).
- Tested: the same seed gives the identical picture pixel for pixel; a new seed gives a different one (the known-bad); no page errors.

---

## v0+6 · 2026-12-09 · knotwork, a port, and a door (appended)

- `gallery/knotwork-mailbox.html`: one closed cord, p laps × m twists with gcd(m, p) = 1, so it really is a single cord.
  Every crossing is found and set strictly over-under along the cord. Tested on 30 seeds: 0 out of alternation.
  Known-bad: flipping one crossing must be reported (it is).
- `gallery/stipple-canoe.html`: the stipple plate ported to the browser, with new dots every pull.
- `index.html` gains an appended v0+6 section with a link to the gallery; nothing above it changed.

---

## v0+7 · 2026-12-09 · glass, a last port, a shelf, and CI (appended)

- `gallery/stained-glass-water-tower.html`: the scene is drawn as shapes, and each shape is cut into its own panes
  (seeded Voronoi kept inside its shape), then leaded and lit from behind. Tested: 0 shapes left without glass, and 0 panes crossing a shape's edge.
- `gallery/linocut-radio.html`: the last early picture, now generative (two plates, red off register, new pull each load).
- The gallery's front page now has a **shelf**: seed links to the exact pulls sent each turn.
- `.github/workflows/tests.yml`: every push runs the kernel (`make test`), both colour verifiers, and all nine browser suites.

---

## v0+8 · 2026-12-09 · marbling, the shelf as a file, and the light (appended)

[![tests](https://github.com/DavidWise01/ledger/actions/workflows/tests.yml/badge.svg)](https://github.com/DavidWise01/ledger/actions/workflows/tests.yml)

- `gallery/marbling-bobber.html`: ebru. Each drop moves the floating paint by p → c + (p − c)·√(1 + r²/|p − c|²), which preserves area
  exactly. The page checks itself: a square keeps 10,000 px² under a drop and under a comb, and a wrong rule inflates it 81% (the known-bad).
- `gallery/shelf.json`: the shelf is now one line per seed; `tests/shelf_test.py` checks every entry points at a real page.
- The badge above is CI's light: green when every suite passes.

---

## v0+9 · 2026-12-09 · the riso wheel, the seed lock, the cards' checks (appended)

- `gallery/riso-ferris-wheel.html`: three ink drums laid down as grain, off register, overprinted by multiplying.
  It checks gravity: every car hangs straight below its pin, at every wheel angle (20 seeds tested). The known-bad, cars swung 0.4 rad, is caught.
- **Seed lock** (`tests/seedlock_test.py`, `gallery/seedlock.json`): every shelf seed is redrawn on each push and fails if more than 1% of its
  160×112 thumbnail clearly changed. The known-bad is the neighbouring seed, which must fail for every entry (it does: the closest is 2.29%).
  A first version at 32×24 let 3 of 8 neighbours through; that one is in the graveyard.
- The gallery cards now say what each picture checks about itself. CI runs on current action versions, with Playwright pinned to 1.65.3.

---

## v0+10 · 2026-12-09 · the Einstein–Rosen bridge, in op art (appended)

- `gallery/op-art-einstein-rosen.html`: a checkerboard on Flamm's paraboloid z = 2√(r_s(r − r_s)), both sheets, with rings spaced at equal
  **proper** distance ℓ(r) = √(r(r−r_s)) + r_s·ln(√(r/r_s) + √(r/r_s − 1)), so every square is the same true size on the curved surface.
  It checks itself (spacing error ~1e-15, slope error ~1e-9); the known-bad is a log-shaped funnel, which fails the slope check.

---

## v0+11 · 2026-12-09 · two ships in a swell (appended)

- `gallery/watercolour-two-ships.html`: the sailors' version of the Casimir effect. Out in the swell every wavelength pushes on the hulls;
  between them only whole half-waves fit. Painted as stacked transparent washes (each shape's edge jittered, then glazed in feathered layers).
  It checks every wave between the hulls ends at both hulls; the known-bad, 2.5 half-waves, doesn't.

---

## v0+12 · 2026-12-09 · the moon over Ur (appended)

- `gallery/sumi-e-moon-over-ur.html`: ink wash on rice paper. The moon is unpainted paper, its phase set by the base-60 month
  29;31,50,8,20 days. The red seal counts the moon's day in wedges (corner wedge = 10, straight = 1).
  Both checks read the painted **pixels**: the lit share against (1 − cos)/2, and the seal read back wedge by wedge.
  The known-bad paints over one wedge, and the reading drops by one. The first version's checks read only the code's intentions; see graveyard/012.

---

## v0+13 · 2026-12-09 · the river road, a cylinder seal (appended)

- `gallery/cylinder-seal-river-road.html`: a seal carved as a height map (river, reed boat with lamps, palm, temple terrace,
  crescent, Inana's star, a name panel in wedges), rolled across clay with uneven pressure and lit as relief.
  The self-check reads the finished clay **pixels**: the autocorrelation peak must sit at exactly one turn of the seal (±1 px), r > 0.9.
  The known-bad draws five separate hand copies instead of one rolled seal; the repeat at the circumference drops to ~0.46.

---

## v0+14 · 2026-12-09 · the fern on the windowsill, and the H1 audit (appended)

- `gallery/cyanotype-fern.html`: a sun print (fern, dandelion clock, a key) with an 8-step test strip. Darkness follows
  D = 1 − e^(−t/τ). The self-check reads the strip's **pixels**, fits τ and matches it to the paper's τ (to under 0.1%).
  The known-bad, a straight-line darkening, misses τ by ~46%.
- `audits/h1-gallery.md`: every gallery self-check graded PAINT / MODEL / COUNT. 3 PAINT, 7 MODEL, 3 COUNT (sampler, stipple, linocut: these can't fail).
  The fix order is in the file; pages stay frozen, and the fixes arrive as appended tests.

---

## v0+15 · 2026-12-09 · the lake limited, and the three COUNT pages fixed (appended)

- `gallery/deco-lake-limited.html`: an Art Deco railway poster. The self-check walks an arc of clear sky round the sun and counts stripe
  edges in the **pixels**; a colour has to hold 4 samples running to count, so anti-aliased edges can't double it.
  It equals the edges the painted wedges should show, on 61 of 61 seeds tried. Known-bad: one wedge painted its neighbour's colour → 2 edges fewer.
- `tests/gallery_h1_pixels_test.py`: the three COUNT pages from `audits/h1-gallery.md` now have pixel checks, without editing the frozen pages.
  The test records the canvas calls as they're made, then reads the finished pixels:
  - linocut: the red plate's offset read from the printed **edges** = the claimed offset (filled areas were too flat to tell 3 px apart);
  - stipple: ink under every one of 66,507 dots;
  - sampler: thread at the centre of every one of 2,700 stitches.
  Each has a known-bad that removes paint but leaves the page's own number unchanged.

---

## v0+16 · 2026-12-09 · the heron on the bathhouse floor, and riso moved to a pixel check (appended)

- `gallery/mosaic-heron.html`: a floor mosaic, with large tiles for sky and water and cut tiles for the heron and the sun's edge.
  The self-check flood-fills the finished **pixels**: every patch of colour fenced in by grout is one tile, and the count must equal the tiles laid
  (4,656 for seed 79; 41 of 41 seeds exact). The first version came up 1 to 3 short on most seeds: rotation and jitter let
  neighbouring large tiles touch through an anti-aliased pixel. Widening the grout fixed it; the threshold was left alone.
  Known-bad: one tile pushed against its neighbour, so the count drops.
- `tests/gallery_h1_riso_test.py`: reads each car's printed outline in its ink layer and checks it hangs straight below its pin.
  273 of 288 cars are readable over 21 seeds; the rest overlap other shapes in the same ink and are counted unreadable, not passed.
  The worst offset is 0.93 px. Known-bad: a car painted 6 px sideways reads as 5.6 px swung.

---

## v0+18 · 2026-12-09 · the island survey; watercolour and riso read from the finished picture (appended)

- `gallery/contour-island-survey.html`: a hand-tinted topographic map, with a 10 ft interval and every fifth line heavy.
  The self-check counts contour-ink pixels along five transects of the finished map and compares them with the height steps the island calls for
  (253 = 253 for seed 1890; 25 of 25 islands). Known-bad: leave the 50 ft line unpainted, and 13 marks go missing.
- `tests/gallery_h1_ships_test.py`: watercolour's standing waves are read from the painted water. The darkest pixel in each wave's band gives its height
  at every column; the lobes counted equal the half-waves (16 of 16 paintings), and both ends sit at the hull within 2.2 px.
  Known-bad: the first wave painted as 2.5 half-waves. The page still says "all fit"; the pixels show it 4.5 px off the hull.
- `tests/gallery_h1_riso_print_test.py`: riso cars read from the **final grainy print**. Each pixel's colour is separated back into the three inks,
  the grain is smoothed over 5×5 pixels, and the outlines are read. 140 of 146 cars are readable; the worst offset is 1.36 px, against a 2 px bar. Known-bad: 6 px reads as 5.7.

---

## v0+19 · 2026-12-09 · the lighthouse keeper's box; op art read from its rings; the engraving gets its card (appended)

- `gallery/papercut-lighthouse.html`: a layered paper cut, with 5 to 8 sheets from pale far hills to dark near ones, soft gap shadows, and a lighthouse with its beam.
  The self-check finds each sheet's flat paper colour in the finished **pixels** (≥ 200 samples each); all sheets show on 41 of 41 seeds.
  Known-bad: two sheets cut from the same paper, and the picture shows one sheet fewer.
- `tests/gallery_h1_opart_test.py`: op art's rings are read from the painted checkerboard. The test replays the page's own seeded dice to recover tilt and twist,
  walks out along each sector on the near sheet, and reads the colour flips. Each square is a flat quad, so its painted edge is the **chord**
  between its corners, not the circle, and the expected edge is that chord, projected. The outer 45% of edges are scored (inner rings hide behind the far sheet):
  12 of 12 boards, every edge at equal proper distance. Known-bad: rings equally spaced in plain radius fit at most 52% of the same edges.
- `gallery/index.html`: a card for the other session's engraving (v0+17), which had none.

---

## v0+22 · 2026-12-09 · the ice village; marbling read from its rings (appended)

- `gallery/pixel-ice-village.html`: 16-colour pixel art on a 200×150 grid, with every fade Bayer-dithered.
  The self-check reads the ice from the finished **pixels**: in each 4×4 block of a reserved strip, the share of pale pixels must match the intended lightness
  within 1/16, with 16 or fewer colours on screen (31 of 31 seeds). Known-bad: dither off, and the ice bands into stripes (7.3/16 off).
- `tests/gallery_h1_ebru_test.py`: marbling's bobber drops measured from the painted rings. Edges are read along 180 rays at the half-coverage crossing,
  sub-pixel: the worst edge error is 0.17 px, and the drawn rings hold πr² apart from polygon corners (1.14%). Known-bad: a drop that pushes paint without keeping area grows the red ring by 92% or more.
  Two earlier readers are in `graveyard/013.md`: comb-area (a shear carries paint across the frame) and pixel-count (it loses edge pixels).

---

## v0+23 · 2026-12-09 · snow on the bridge; the last three pictures read from their paint (appended)

- `gallery/ukiyoe-snow-bridge.html`: an original woodblock print with a bokashi sky (indigo wiped to bare paper in one pass).
  The self-check reads the sky row by row down a clear strip of the finished **print** and fits where each row sits between ink and paper:
  the result must be a straight line from 0 to 1 (slope 1 ± 0.03, scatter < 2%), on 41 of 41 prints. Known-bad: a flat sky, slope 0.03.
- `tests/gallery_h1_last3_test.py`: knotwork, stained glass and chalkboard, read from the paint.
  - Knotwork: 410 of 410 crossings show the right strand on top.
  - Stained glass: every sampled boundary between shapes is lead.
  - Chalkboard: the truck bed's painted length and height match the board's numbers to 0.04 ft.
  Each has a known-bad. The two first readers that measured the wrong object are in `graveyard/014.md`.

---

## v0+25 · 2026-12-09 · flowers and leaves, a Jacquard damask (appended)

- `gallery/jacquard-flowers-and-leaves.html`: a 120×120-end damask (5-end satin, figure and ground reversed), woven from a seeded flower-and-leaf motif.
  The self-check reads all 14,400 crossings from the finished **cloth**: the thread on top is the one whose shine runs along it, and it must match the card.
  14,400 of 14,400 on 21 of 21 seeds. Known-bad: one broken warp end that never lifts, and exactly that column reads wrong.
  The picture for the turn that began the poetical-science instrument (the 42 hymns as punched cards).

---

## v0+26 · 2026-12-09 · the night watch, a planisphere (appended)

- `gallery/planisphere-night-watch.html`: a seeded northern sky in polar stereographic projection (pole to −30°), with hour lines, rings and star figures.
  The self-check finds every star whose dot stands clear of its neighbours on the finished **map** and measures its brightness-weighted centre against the projection:
  within 0.6 px on 41 of 41 skies (worst 0.35 px). Known-bad: drawn with the equidistant rule, most stars are not where stereographic puts them.
  First reader judged in degrees, but near the pole a degree is about 2 px. It also read in a square window that let neighbours in at the corners. Both are fixed.

---

## v0+27 · 2026-12-09 · the Engine Hymns go live; seed lock bars per page (appended)

- `engine/index.html` (live at `/ledger/engine/`): the 42 temple hymns as **poetical science**, Lovelace's phrase for her method.
  - v0: each hymn is a 12-hole card (6 holes for its number, 5 for its lines, 1 parity) with an operation in a Note-G-style running total and an original couplet. The woven cloth decodes back from its pixels, 42/42.
  - v0+1: the total added in base 60 with carries (8 carries → 8,20 = 500, drawn in wedges and counted back), a reading loom, and the card chain up close.
  - v0+2: Note G's own task, the Bernoulli numbers in exact fractions (her B₇ = today's B₈ = −1/30), beside the hymns; the card chain as two voices, which the page renders offline and decodes back from pitch, 42/42.
  - `tests/engine_hymns_test.py`: 20 checks, each section with a known-bad.
- `index.html`: an appended door to the Engine Hymns.
- `tests/seedlock_test.py` + `gallery/seedlock_tol.json`: each page now has its own bar, a third of the gap to its neighbour seed, clamped to 0.4–1.0%.
  The planisphere's dark sky had left a neighbour gap of only 1.09% against the shared 1.0% bar; its bar is now 0.40%.
  GitHub's machine drifts only the riso page (0.73%, bar 1.0%).

---

## v0+28 · 2026-12-09 · the copyist's air, an engraved score (appended)

- `gallery/score-copyists-air.html`: an original 64-note air in four systems, engraved on cream paper, with a play button.
  The self-check finds each notehead on the finished **page** (rows where a staff or ledger line runs past the head are skipped),
  turns its height into a step of the staff, and compares it with the tune: 64/64 on 31 of 31 seeds. Known-bad: note 21 a step too high, and only note 21 reads wrong.

---

## v0+30 · 2026-12-09 · a script gate before every commit; the score sings the Engine's tune; her own table, slip and all (appended)

- `tools/check_scripts.js` (+ `tools/pre-commit`, CI kernel job): every inline `<script>` on every page must pass `node --check`.
  Its known-bad runs first: a `//` comment swallowing the rest of a one-line block, the slip that broke a page twice, must be caught. 43/43 scripts parse.
- `gallery/score-copyists-air.html` v0+1: the Engine Hymns' line-count voice engraved on a bass staff, spelled from the cards' holes
  (5 bits → semitones above A1), with sharps. The page reads every head's height and every sharp back off the paint: 42/42, 11 sharps.
  The test checks the score's cards against the Engine Hymns page card for card. Known-bad: card 18 a semitone sharp, and only card 18 reads wrong.
  The number voice climbs one semitone a card, so it is played, not engraved; the play button sounds both voices in the Engine's order.
- `engine/index.html` v0+3: Note G's own table, 25 operations on V1–V24, 13–23 repeating: 36 turns, V24 = −1/30, with A₁, A₃, A₅ = 4, 14, 28/3.
  A switch puts operation 4 back as printed (V5 ÷ V4): V24 = 139/630, and the two runs part at turn 4. Dissent recorded in W5: the slipped run
  paints the same operation tape, so a tape-only check would pass the bug. `tests/engine_hymns_test.py`: 28 checks.

---

## v0+31 · 2026-12-09 · the curve nobody drew, string art (appended)

- `gallery/string-art-cardioid.html`: pale thread on a walnut board, wound nail k to nail 2k round 180–240 brass nails; the straight threads make a cardioid.
  Each thread touches it at (2A + B)/3 (checked numerically to 7e-6 before building). The self-check steps out across the curve on the finished **paint**
  and finds where the thread share of a strip along the curve holds at half its peak for 3 px: median ≤ 1 px, 95% ≤ 1.5 px from the cardioid on 41 of 41 boards.
  Known-bad: wound nail k to 3k (a nephroid), caught on 41 of 41. Three readers died first (graveyard/015.md).

---

## v0+33 · 2026-12-09 · every page run headless; her table chained; two threads on one board (appended)

- `tests/pages_smoke_test.py` (CI): opens all 42 pages headless and fails on any page error. `tools/check_scripts.js` proves scripts parse; this proves they run.
  Known-bad first: a script that parses but crashes when it runs (last turn's `C` name clash, reduced to three lines) must be caught. 42/42 pages run clean.
- `engine/index.html` v0+4: her table run for n = 1, 2, 3, 4, each answer left in V21, V22, V23, V24 and read by the runs after it, nothing typed in:
  1/6, −1/30, 1/42, −1/30 in 9, 14, 25, 36 turns (84), the run lengths read back off a painted tape. Known-bad: operation 4 as printed, carried down
  the chain: 3/2, −13/6, 211/30, −25621/630. The n = 1 branch (operation 7 straight to 24) is my reading (AMBER). 32 checks.
- `gallery/string-art-cardioid.html` v0+1: a second board, blue thread nail k to 2k and gold nail k to 3k. Each curve is read from its own colour
  against (2A + B)/3 and (3A + B)/4, with nothing judged within 14 px of the other curve. 21 of 21 boards; known-bad: blue wound k to 4k fails the heart
  and leaves the kidney passing (20/20), so the two checks are separate.

---

## v0+34 · 2026-12-09 · the evening ferry, a red-cyan anaglyph (appended)

- `gallery/anaglyph-lake-ferry.html`: two eyes' views of a lake at evening, left eye in red, right eye in cyan, each layer shifted by its own depth:
  mountains behind the page, the lake on it, the boathouse, ferry and pier post in front. A button shows the two eyes apart.
  The self-check finds each object's edge in the red and in the green channel of the finished **pixels** (half-way crossing, sub-pixel, 5 rows averaged)
  and measures the gap: within 0.5 px of the depth each was given on 31 of 31 evenings (worst 0.06 px). The near hills are drawn but not probed.
  Known-bad: the ferry drawn with its depth flipped is caught at the ferry's two probes and nowhere else, 31 of 31.

---

## v0+35 · 2026-12-09 · the smoke test waits for each page's own signals and presses every button; her chain past Note G; the anaglyph's hills (appended)

- `tests/pages_smoke_test.py` rewritten: for each of 43 pages it waits until every global the page publishes (`window.art`, `window.engine6`, … found
  by scanning its source; 63 signals) exists, up to 40 s, then presses every visible button (70+), and fails on any page error.
  Three known-bads run first: a throw at 3.5 s with the signal at 4 s (a fixed 2.5 s wait missed it), a button handler that throws, and the `C` name clash.
- `engine/index.html` v0+5: her table chained on to n = 8, answers in V25–V28: 5/66, −691/2730, 7/6, −3617/510, all eight equal to v0+2's modern
  recurrence; 11 more turns each run (47, 58, 69, 80), read back off painted bars. Known-bad: the loop one pass short is wrong from n = 3 on. 36 checks.
- `gallery/anaglyph-lake-ferry.html` v0+1: the near hills probed on their sloping tops; every layer with an edge (5 of 5; the lake is the page plane)
  now measured, worst 0.15 px. Correction: the v0 reader measured 4 layers, not 5 of 6 as last turn's note said.
  Known-bad: the hills drawn with their depth flipped, caught 31/31, no other layer blamed. The first known-bad flipped the plan the reader reads from
  and so could not fail (graveyard/016.md).

---

## v0+36 · 2026-12-09 · the courtyard stars, zellige (appended)

- `gallery/zellige-courtyard-stars.html`: a glazed tile floor of eight-pointed stars, octagons and rosettes, cross tiles between, a dark border.
  The self-check turns every whole star an eighth round on the finished **pixels** (bilinear, out to 0.95 of its radius, where only star and plain ground
  can be) and takes the worst of its eight 45° wedges, in grey levels. A first cut averaged the whole disc, which diluted a chipped point across eight
  wedges (good 4.1, chipped 7.1). Per wedge: good stars at most 5.8, a chipped point at least 17.7 on 31 floors; the bar sits at 10 in that gap, and held
  on 30 fresh floors (good at most 5.9, chipped at least 17.9). Known-bad: one star cut with a point short, caught, and only that star.

---

## v0+37 · 2026-12-10 · every switch ticked; every star's heading; digits per run; a print ad of its own each turn (appended)

- `tests/pages_smoke_test.py`: every visible checkbox is now ticked and unticked too (the slip switches, the short loop), after the buttons.
  A fourth known-bad first: a checkbox whose handler throws. 46/46 pages run clean (the two ad pages included).
- `engine/index.html` v0+6: the chain run to n = 40, counting the digits of the widest number any column held: past 40 digits at n = 30, past 50 at n = 36;
  bar heights read back 40/40. Known-bad: watching only the answers, 20 wheels seem enough until n = 20; every column says n = 18.
  Wheel sizes of 40 or 50 digits are cited from others (AMBER); digits are counted as if each fraction were two integer columns (AMBER). 40 checks.
- `gallery/zellige-courtyard-stars.html` v0+1: each star's heading read from the eight-fold phase round a ring through its points, against the floor's
  consensus, in px at a point's tip: worst 0.01 px on 31 floors. Known-bads: a star set down turned 22.5° (≥ 23 px) or only 4° (≥ 3.9 px) is caught
  alone, while the eighth-turn check still passes it: the blind spot, shown.
- `ads/`: one standalone 1960s print ad per turn from now on, with an index. Earlier ads live inside the Engine Hymns page.

---

## v0+38 · 2026-12-10 · seven pieces of one square, a tangram (appended)

- `gallery/tangram-seven-pieces.html`: seven lacquered pieces laid back in their square on a dark cloth, each shrunk by the same factor so a dark gap
  shows round every piece. The self-check measures each piece's COVERAGE on the finished **pixels** (each pixel matched to the lacquer whose line to the
  background it lies nearest, counted as the fraction of the way along it; the background line itself competes), divides by the piece's true area
  (¼, ⅛, 1/16), and compares with the median of the seven: worst 0.49% on 61 of 61 squares. Known-bad: the medium triangle cut 5% too big each way is
  caught alone, 61 of 61, at 9.5% or more. Six readers and layouts died first (graveyard/017.md).

---

## v0+40 · 2026-12-10 · every slider dragged; the tangram checked for shape; thumbnails on the ads (appended)

- `tests/pages_smoke_test.py`: every visible slider is now dragged to its minimum, its maximum and back, after the buttons and checkboxes.
  A fifth known-bad first: a slider whose handler throws only near its far end. 47/47 pages run clean, 9 sliders dragged.
- `gallery/tangram-seven-pieces.html` v0+1: each piece's SHAPE, as the ratio of its two principal moments (from the same coverage-weighted pixels):
  3 for every right-angled triangle, 1 for the square, 6.854 for the parallelogram. Worst 0.74% on 31 squares (bar 6%).
  Known-bad: the square cut as a rhombus of exactly its drawn size reads 1.22–1.23; the size check passes it (the blind spot), the shape check
  catches it alone.
- `ads/index.html`: a thumbnail for each ad.

---

## v0+41 · 2026-12-10 · the folding sheet, a Miura-ori crease pattern (appended)

- `gallery/origami-miura-creases.html`: a sheet ruled in red mountain and blue valley folds, zigzag columns crossing straight rows.
  At every interior crossing a ring on the finished **pixels** (bilinear, ink weighted, measured from the paper's own tint) finds the four creases,
  their angles and their colours, and checks three local rules for folding flat: Kawasaki (alternate angles 180°, worst 0.67° on 61 sheets),
  Maekawa (|M − V| = 2) and Big-Little-Big (the crease between the two small angles is the odd one out). Whether the whole sheet folds is not checked.
  Known-bads: a zigzag piece bent 6° fails Kawasaki at exactly its two ends; a row piece inked the wrong way fails Maekawa at exactly its two ends;
  my first draft (every row one colour) passes Kawasaki AND Maekawa everywhere and fails Big-Little-Big at every crossing (graveyard/018.md).
- `ads/2026-12-10-two-rules-werent-enough.html`: this turn's print ad.

---

## v0+42 · 2026-12-10 · the whole sheet folded in 3D; a lint for swallowed code; one recommendation retracted (appended)

- `gallery/origami-miura-creases.html` v0+1: every crease fitted along its whole length; every panel's folded position derived two ways (along its row,
  and down from the panel above) so every crease takes part; worst disagreement 1.25 px on 31 sheets; the folded stack drawn in 3D.
  Known-bad: one interior zigzag bent 6° breaks the folded sheet (23 px or more, 31/31). Two dead first cuts, a border-only walk and a tilt known-bad
  that wasn't a fault: if every crossing passes Kawasaki the whole sheet is consistent, so this adds precision, not a rule (graveyard/019.md).
- `tools/check_scripts.js`: a SWALLOW LINT. A trailing `//` comment whose text carries code is flagged, since `node --check` can't see code that was
  swallowed and still parses. Known-bad: the real line that silently hid the spirograph's ink loop. 60/60 clean.
- Retracted (DEAD): checking the crossings on the paper's edge. A crease that runs off the paper puts no rule on folding flat there, and a miscoloured
  edge crease already fails Maekawa at its inside end.
- Standing practice from here: when a picture's first draft is wrong AS A DRAWING (the origami's one-colour rows), that draft becomes a known-bad the
  checks must fail. This turn's spirograph errors were all in the readers and the layout, not the drawing, so it has none.

---

## v0+43 · 2026-12-10 · the kitchen table, a spirograph (appended)

- `gallery/spirograph-kitchen-table.html`: up to three ballpoint flowers in a pinned 96-150 tooth ring, each nested in its own band (outside in, tips
  inside the last one's inner edge, pens at least 25 px off-centre, rims dipping at least 6 px between tips).
  The self-check reads each pen colour on the finished **pixels** (along the paper-to-ink line, inside the ring only): reach within 2.5 px of
  (R − r + d) tooth-lengths, and petals = separate tip stretches touching that reach, which must equal ring/gcd(ring, wheel). 81 of 81 boards.
  Known-bad: the blue wheel one tooth bigger, caught on blue alone, 81/81. Nine readers and layouts died first (graveyard/020.md).
- `ads/2026-12-10-count-the-tips.html`: this turn's print ad.

---

## v0+44 · 2026-12-10 · the outside wheel; a lint for swallowed one-liners; the graveyard's front gate; one more recommendation retracted (appended)

- Retracted (DEAD): "use a coverage tool to find swallowed code". Code swallowed into a comment isn't code any more, so coverage can't see it.
- `tools/check_scripts.js`: the swallow lint now also flags a compact assignment inside a trailing comment (`marked=true`; this code style never spaces `=`,
  prose does). Measured first: 0 hits on the repo's real comments. Known-bads: the swallowed assignment is flagged; the prose "s = 0 on G2" is not.
- `gallery/spirograph-kitchen-table.html` v0+1: a wheel rolled OUTSIDE a fixed gear (an epitrochoid): petals R/r, reach (R + r + d), checked in Python;
  only wheels that go round exactly once, because several passes blur the rim into a circle nobody can count. 61/61; one tooth off caught 61/61.
  Three readers died first (graveyard/021.md).
- `graveyard/index.html`: the 21 tombstones grouped by the five lessons they repeat, with a check that every stone is filed exactly once.

---

## v0+45 · 2026-12-10 · the dry garden, raked gravel (appended)

- `gallery/raked-gravel-garden.html`: grey gravel raked in straight grooves, with rings round three to five mossy rocks, in a timber edge.
  The self-check measures the groove spacing on the finished **pixels**, down open columns that miss every rock's rings and outward from each rock
  (the mean at each radius), as the period whose sinusoid best fits (0.01 px steps), against the rake's tine spacing: worst 0.12 px on 31 mornings
  (bar 0.25 px). Known-bad: one rock raked with a rake 25% wider is caught at that rock only, with the open gravel still right, 31/31.
- `ads/2026-12-10-one-rake-everywhere.html`: this turn's print ad.

---

## v0+46 · 2026-12-10 · rocks in their rings; the graveyard files itself; a habit: can it see the fault? (appended)

- Habit, from here: before building a fix, one line on whether it can even see the fault it is meant to catch. Applied this turn to both rows below.
- `gallery/raked-gravel-garden.html` v0+1: each rock's colour centroid (rock and moss run warm, gravel and its shadow cool) against its rings' best-fit
  centre. Measured FIRST: untouched lumpy rocks sit up to 3.2 px off their rings, so the bar is 4 px and a nudge under about 5 px is not claimed (the
  page says so). Known-bad: one rock nudged 7 px after raking (its outline moved, its rings not) is caught alone, 31/31 (smallest catch 5.15 px).
- `graveyard/*.md`: every tombstone now carries a `LESSON` tag; `tests/graveyard_test.py` holds `graveyard/index.html`'s grouping to those tags and
  checks every stone is filed exactly once. Known-bad: a stone moved to the wrong lesson in a copy of the grouping is caught.

---

## v0+47 · 2026-12-10 · the stamp album, perforation gauges (appended)

- `gallery/stamp-album-perforations.html`: two or three engraved stamps of an invented state on an album page, each with a catalogue line
  ("perf. 12 × 11½": horizontal edges × vertical edges, compound perforation allowed). The self-check walks each edge on the finished **pixels**,
  finds every hole (album colour showing through), fits the pitch through the hole centres and turns it into a gauge (holes per 20 mm at 8 px/mm):
  worst 0.06 off on 61 album pages (bar 0.15). Known-bad: one right edge punched half a gauge finer is caught at exactly that edge, 61/61.
  A first layout let a wide row of stamps run off the canvas; the plan now drops stamps until the row fits.
- `ads/2026-12-10-twelve-by-eleven-and-a-half.html`: this turn's print ad.

---

## v0+48 · 2026-12-10 · the page tester keeps notes; the stamp sheet's rows held straight (appended)

- `tests/pages_smoke_test.py`: writes `tests/out/smoke_report.txt` on every run, one line per page plus every known-bad, and CI keeps it as an artifact
  even when the run fails (`actions/upload-artifact`, `if: always()`). Known-bad: the saved report must name all 5 broken pages DEAD, or the run fails.
  (The one unexplained failure last turn could not be read because I printed only the last line of its output.)
- `gallery/stamp-album-perforations.html` v0+1: a sheet of twelve, comb perforation (no hole at a crossing). Every row and column of holes found hole by
  hole on the finished pixels: DRIFT across the sheet and KINK off a straight line. A tilted row is still straight, so straightness alone can't see it:
  the 0.8° tilt known-bad is caught by drift while the kink test stays silent (41/41); the 3 px step is caught by kink (41/41). A first reader's window
  reached the crossing column's nearest hole and read an 11 px kink on good sheets; it now stays within half a pitch of the line.

---

## v0+49 · 2026-12-10 · one event on the film, a bubble chamber (appended)

- `gallery/bubble-chamber-event.html`: a beam particle ends at a vertex; three to four charged tracks curl out in a 1.5 T field, with a log of each.
  The self-check finds the bubbles on the finished **film**, links them into tracks, fits each track's circle (algebraic, then geometric), and holds its
  radius to K·p/B and its curl to the sign of its charge: within 2.2% on 61 of 61 frames (bar 3%: thin, stated on the page).
  Known-bads, each caught at that track alone 61/61: one charge flipped; one momentum doubled. Seven readers and plans died first (graveyard/022.md).
- `ads/2026-12-10-which-way-did-it-curl.html`: this turn's print ad.

---

## v0+50 · 2026-12-10 · the electron that winds in; how close the tracks can stand (appended)

- `gallery/bubble-chamber-event.html` v0+1: a second film with an electron whose momentum falls along its path (it spirals in) and a pion beside it
  that keeps its radius. The energy-loss model is simplified (momentum falling in proportion to path length): AMBER as physics. The reader splits the
  film into its two separate strings of bubbles, measures each along its own length, and compares the radius over the second half with the first:
  electron within 0.013 of the model's 0.66, pion within 0.05 of 1, on 61 of 61 frames (bar 0.15). Known-bads, each 61/61: the electron drawn without
  losing energy; the pion drawn losing it. Five readers died first (graveyard/023.md).
- Track spacing, MEASURED before touching anything (v0 reader, 20 frames each): 24 px gives 3.15 tracks a frame, worst 1.4%; 18 px gives 3.95, worst 1.5%;
  14 px gives 4.55, worst 2.5%. v0 stays frozen at 24; 18 px is the safe step if a v0+n ever wants more tracks.

## v0+51 · 2026-12-10 · where the plate holds still, a Chladni plate (appended)

- `gallery/chladni-plate-sand.html`: sand on a bowed brass plate, settled on the still lines of f = cos(mπx)cos(nπy) − cos(nπx)cos(mπy), the textbook
  free-edge approximation (AMBER as physics, LIT as a check of the drawing against it). The self-check slides along 4 to 9 chosen scan lines across the
  finished plate and counts the heaps of sand: every heap within 4 px of a predicted crossing, worst 3.25 px on 81 of 81 plates (a 0.75 px margin, stated).
  Known-bad: the plate drawn one mode up, caught 81/81 with at least 4 lines disagreeing. The bow (ornament) first leaned onto the plate and was read
  as sand (graveyard/024.md).
- `ads/2026-12-10-where-the-plate-holds-still.html`: this turn's print ad.
- A pass/fail history page was NOT built: Pages can't read CI artifacts, and letting CI commit history back needs write permission, a setting only the
  owner can change.

---

## v0+52 · 2026-12-10 · the Chladni plate read the other way (appended)

- Measured first, on 2,746 heaps over 81 plates: weighted centre worst 3.25 px, raw centroid 3.18, a parabola on the peak 5.04. The spread comes from
  where the grains land, not the method, so the method stays and the 0.75 px margin stays stated. (Recommended fix retracted: DEAD.)
- `gallery/chladni-plate-sand.html` v0+1: the same plate read down its columns. The pattern changes sign across the diagonal, so its still lines mirror,
  and the column at x = v must meet them where the row at y = v does: 81 of 81, worst 3.01 px. Known-bad: the bow drawn across the plate, caught by the
  rows 81/81. The columns catch it only 16/81, because a bow running down the plate lies between them; stated on the page.
- The bubble chamber at 18 px spacing (v0+2) was NOT built this turn: v0's plan, reader and canvas are tangled together, and appending a second
  version without touching the frozen one costs an estimated 6 to 8 calls for a change nobody has asked to see yet.

## v0+53 · 2026-12-10 · never once wrong about the sun, a garden sundial (appended)

- `gallery/sundial-verdigris-garden.html`: a horizontal bronze sundial for a seeded latitude, with the gnomon's shadow at a seeded solar time.
  Geometry checked in Node first: on 1,400 cases the shadow of the gnomon's sloping edge lies on the hour line atan(sin φ · tan 15°h) to 1e-14°.
  The self-check reads the finished pixels by angle round the line root: every visible hour line within 0.22° (bar 0.6°), the shadow's far edge within
  0.54° of its hour (bar 1.5°), on 61 of 61 afternoons. Known-bads, each 61/61: the dial cut for a latitude 12° further north; the shadow an hour late.
  Three readers died first (graveyard/025.md).
- `ads/2026-12-10-never-once-wrong-about-the-sun.html`: this turn's print ad.

---

## v0+54 · 2026-12-10 · the sundial's shadow is a calendar; the plate's bow laid the other way (appended)

- `gallery/sundial-verdigris-garden.html` v0+1: the shadow's reach along a ray just inside its measured edge, against where that ray leaves the shadow
  triangle for the planned sun: within 2.47 px (bar 3 px) on all 76 measurable afternoons of 81; 5 shadows run into the rim and are declared not
  measurable. The sun's declination solved back from the reach alone: within 0.49°. Known-bads: a shadow for a date three months off (76/76, smallest
  miss 13.1 px); a southern dial read as northern, caught by its shadow 81/81. The hour-line fan is the same both ways, stated on the page.
- `gallery/chladni-plate-sand.html` v0+2: the bow laid side to side, where the columns must object: 81/81, at least 4 columns each.
- Bubble chamber at 18 px: still waiting on the owner's call.

## v0+55 · 2026-12-10 · better at sitting still, an oscilloscope (appended)

- `gallery/oscilloscope-two-forks.html`: two tuning forks on the X and Y inputs draw a Lissajous figure. Checked in Node first: top touches = b and
  right touches = a for every closed figure; 6 of 72 test cases fail, all folded phases, which the plan refuses. The self-check counts and places the
  touches on the finished screen: 81 of 81 screens, 12 intervals, every touch within 2.73 px (bar 4 px). Known-bad: the sideways fork one step
  faster, caught 81/81. Three deaths this turn (graveyard/026.md).
- `ads/2026-12-10-better-at-sitting-still.html`: this turn's print ad.

---

## v0+56 · 2026-12-10 · the figure that will not hold still (appended)

- `gallery/oscilloscope-two-forks.html` v0+1: four frames, 0.05 s apart, of two forks a little out of tune (an octave or a fifth, so the touches stay
  clear on a quarter-size screen). Every touch in every frame within 1.77 px of the rolling figure (bar 4 px); the detuning solved back from where
  the touches slid, within 4% of what was drawn; 61 of 61. Known-bads, 61/61 each: frames rolled twice as fast (solved back as ×1.96); the main
  figure drawn at a folded phase, caught loudly by its count.
- The sundial's yearly curve was held this turn to pay for the two rows above. Bubble chamber at 18 px: still the owner's call.

## v0+57 · 2026-12-10 · one tooth too many, a blueprint (appended)

- `gallery/blueprint-gear-train.html`: three meshing spur gears, white on Prussian blue. Each gear's teeth counted on the finished drawing along a
  ring just inside its pitch circle: tooth edges ÷ 2, every edge within 0.9 px of the straight flank's exact crossing (bar 2 px), the sectors where a
  neighbour's teeth cross the ring left out of both reading and prediction; 81 of 81. Known-bad: the middle gear cut with one tooth too many,
  caught 81/81 and only on that gear. Gear centres come from the plan, stated on the page. The checks passed while the third gear's teeth
  overlapped the second's: the rolling phase's sign was flipped, and it was caught by eye (graveyard/027.md).
- `ads/2026-12-10-one-tooth-too-many.html`: this turn's print ad.

---

## v0+58 · 2026-12-10 · do the gears mesh? and a correction to v0+57 (appended)

- `gallery/blueprint-gear-train.html` v0+1: each gear's tooth phase read from the drawing (edges paired across each tooth on a ring near the tips), and
  at each contact the rule that a tooth sits in the middle of a gap: within 0.28 px on 81 of 81 drawings (bar 1.5 px of a 22 px circular pitch).
  Known-bads: gear C turned half a tooth, 81/81; gear C rolled the wrong way, 59/59 wherever the two rolls differ by 3 px or more (22 of 81 drawings
  can't tell them apart, stated on the page).
- **CORRECTION to v0+57 and graveyard/027:** v0+57 said gear C's rolling sign "was flipped, and it was caught by eye". It was not: the sign shipped
  in v0+57 was the wrong one, put there by that eye-check. This turn's mesh check measured it (A–B 0 px, B–C random), a 3× zoom confirmed it, and
  the rule worked on paper gives the original formula. A v0+1 block replaces the planner with the right sign; v0's text stays frozen. The seed lock
  and gallery picture for this page were re-taken, because the drawing is now correct (graveyard/028.md).
- Found while re-taking that lock: turning gear C by a fraction of a tooth moved the 160×112 seed-lock thumbnail by only 0.011%, a hundred times under
  its 1% bar. The seed lock cannot see a fine change like this; only the page's own instrument can.

## v0+59 · 2026-12-10 · grooves on a record, star trails (appended)

- `gallery/star-trails-cabin.html`: a long exposure of the northern sky over pines and a cabin. Checked in Node first: the sky turns 15.0411° an hour
  (once per sidereal day, 86,164 s). The self-check reads the trails in rings around the pole, only where whole circles stay above the trees and inside
  the frame, and turns their median arc back into hours: within 0.59% of the label on 61 of 61 nights (bar 3%). Known-bad: trails for 1.5 × the
  labelled exposure, read back as ×1.49, caught 61/61. The foreground was capped below the read band before the first run (the bow's lesson).
- `ads/2026-12-10-grooves-on-a-record.html`: this turn's print ad.

---

## v0+60 · 2026-12-10 · a measurement lock, beside the seed lock (appended)

- `tests/measurelock_test.py` + `gallery/measurelock.json`: every shelf page at its seed must keep giving the same READINGS (the values in its own
  window signals: 699 readings on 44 pages), numbers within 0.05 + 2%, text and true/false exact. Known-bad: a copy of the blueprint with gear C rolled
  the wrong way fails it (gears2.bc, gears2.ok move), while the thumbnail seed lock sees that same copy move 0.011% (its bar is 1%). Both locks run in
  CI now; the measurement lock sees what a thumbnail can't. Untested so far: whether CI's machine reproduces every reading within tolerance.

## v0+61 · 2026-12-10 · finding north on the photograph (appended)

- `gallery/star-trails-cabin.html` v0+1: the pole found from the picture alone, as the point nearest every across-the-trail gradient line (weighted
  least squares, trail ends and the meteor weighted out): within 2.61 px on 61 of 61 nights (bar 3 px: thin, stated). Measured about the found pole,
  the exposure comes back within 1.9% (bar 3%). Known-bad: the sky drawn turning about a point 30 px off the claimed pole, read 28 px off, 61/61.
  What a still photograph of trails can't tell, stated on the page: which way the sky turned.

## v0+62 · 2026-12-10 · completely true, a snowflake (appended)

- `gallery/snowflake-on-wool.html`: a dendrite flake on a dark wool mitten. The photograph spun against itself about its own centre (found, not
  given); the largest turn 1/n (n = 2 … 8) that lands back, with a score over 0.75, is its order: six on 61 of 61 flakes, the weakest six-fold score
  0.952, the best five-fold −0.035. Known-bad: a five-armed flake, caught 61/61. The first reader read no symmetry at all because the caption pulled
  the centre (graveyard/029.md).
- `ads/2026-12-10-completely-true.html`: this turn's print ad.

---

## v0+63 · 2026-12-10 · the mirror the spin test can't see (appended)

- `gallery/snowflake-on-wool.html` v0+1: the picture folded across the best line through its found centre (quarter-degree steps over a sixth of a
  turn) and matched with itself: 0.932 or better on 61 of 61 flakes (bar 0.9). Known-bad: a pinwheel flake whose branches all lean 12° the same way.
  It keeps six-fold rotation, and the spin test says "6" on all 61; the mirror scores 0.657 at most and catches it 61/61. Each check sees what the
  other can't.
- Star trails' second pole estimate and fading trails: held this turn. CI split into parallel jobs: still the owner's call.

## v0+64 · 2026-12-10 · she handed her the chalk, a ripple tank (appended)

- `gallery/ripple-tank-ceiling.html`: two dippers in a ripple tank, thrown onto a classroom ceiling. Checked in Node first: a circle well outside
  the dippers crosses 4·floor(d/λ + ½) quiet lines (78 of 78 cases). The self-check walks a circle on the finished picture, reads the local contrast,
  and places every quiet place against the minima of the true amplitude as drawn (±20° about the dippers' own axis left out of both): 101 of 101
  tanks, every one within 6.64 px (bar 8 px). Known-bad: dippers 1.25 × further apart than claimed, caught 101/101. Six readers died first
  (graveyard/030.md).
- `ads/2026-12-10-she-handed-her-the-chalk.html`: this turn's print ad.

---

## v0+65 · 2026-12-10 · a broken flake is still ice; the ripples timed (appended)

- Measured first: with one arm snapped to 45%, every one of 41 snowflakes read as having NO symmetry, because the brightness balance point slid
  6–18 px. `gallery/snowflake-on-wool.html` v0+2 finds the centre where the arm stems meet, sharpened to the strongest symmetry of any order (six is
  not assumed): whole flakes 61/61 within 1.06 px; a broken flake is now a KNOWN-GOOD, read as six 61/61 (weakest 0.856); five arms still caught.
- `gallery/ripple-tank-ceiling.html` v0+1: four frames along the dippers' axis; λ from the strip's repeat, the slide between frames, f = v/λ:
  within 0.33% of the motor on 61 of 61 tanks, λ within 0.69%. Known-bad: frames at twice the frequency, read ×1.99, caught 61/61.

## v0+66 · 2026-12-10 · the oak had felt it too, tree rings (appended)

- `gallery/tree-rings-stump.html`: a sanded oak stump. Along eight radii from the pith, the dark latewood bands are counted (the bark's edge closing
  the last ring) and the thinnest ring is dated: age and drought year right on every radius of 101 of 101 stumps. Known-bads, 101/101 each: one ring
  too many; the drought ring three years out. Eight readers died first (graveyard/031.md).
- `ads/2026-12-10-the-oak-had-felt-it-too.html`: this turn's print ad.

---

## v0+67 · 2026-12-10 · how much breakage a snowflake survives; cross-dating (appended)

- Measured, on 21 flakes each, about where their arms meet: one arm snapped, six on all (weakest 0.883); two opposite, six on all (0.819); two adjacent,
  six on all (0.812); three alternate, six on all but the weakest at 0.785, just above the 0.75 line. Three broken arms is where real-ice acceptance ends.
  No page change: the known-good stays one broken arm.
- `gallery/tree-rings-stump.html` v0+1: a core from a barn beam, from a neighbouring tree felled some years before the oak. Its ring pattern, read on
  the finished pixels and slid along the oak's (both divided by their own seven-year running mean), dates its felling year: right on 61 of 61, every
  best match at a correlation of 0.86 or better. Known-bad: the core drawn a year out from its label, caught 61/61. The first plan let the overlap miss
  the drought and dated a core to 2040 (graveyard/032.md).

## v0+68 · 2026-12-10 · the strongest arch, upside down, a hanging chain (appended)

- `gallery/charcoal-hanging-chain.html`: a chain hung between two hooks, in charcoal on grey paper. Checked in Node first: with the sag about equal to
  the half-span, a catenary and a parabola with the same ends and sag differ by about 15 px. The chain's centreline is read on the finished pixels and
  fitted both ways: the catenary's a within 0.37% of the plan on 61 of 61 drawings (bar 3%). Known-bad: the chain drawn as a parabola, caught 61/61,
  the parabola fitting better every time. Thin, stated: on a good drawing the catenary's scatter beats the parabola's by only about 0.4 px; the a
  check carries the instrument.
- `ads/2026-12-10-the-strongest-arch-upside-down.html`: this turn's print ad.

---

## v0+69 · 2026-12-10 · a planted name clash; a chain that couldn't be weighed (appended)

- `tests/pages_smoke_test.py`: a sixth known-bad, a page whose script declares a name the browser already owns (`top`). It dies at load, the syntax
  gate cannot see it, and the smoke test must name it DEAD: it does.
- The weighted chain was measured in Node before drawing and NOT built: each half fitted alone gives its shape constant only to ±4.6% with a drawing's
  wobble, and the halves differ by up to 8%. Recommended instead: one fit with a shared constant against two separate fits (graveyard/033.md).

## v0+70 · 2026-12-10 · red on the inside, a double rainbow (appended)

- `gallery/gouache-double-rainbow.html`: a double rainbow over a field, in gouache. Checked in Node first, from Descartes' minimum deviation in a drop
  (n = 1.331 to 1.343): primary violet 40.65°, red 42.37°; secondary red 50.37°, violet 53.48°, its colours reversed. The painting is read in rings
  round the antisolar point: both bows' red and violet edges, red outside the inner bow and inside the outer on 61 of 61, and the two tan ratios
  within 0.74% (bar 2%) of where the painted colours peak. Known-bads, 61/61 each: the outer bow painted without reversing; the outer bow 6° too close.
- `ads/2026-12-10-red-on-the-inside.html`: this turn's print ad.

---

## v0+71 · 2026-12-10 · one pull, two halves: the weighted chain (appended)

- Measured in Node first (after fixing a sign in my own test, graveyard/034.md): fitting both halves of a weighted chain with one shared constant
  separates a real chain (0.98–1.10 × the scatter of two separate fits) from halves pulling 1.4× apart (11–65 ×).
- `gallery/charcoal-hanging-chain.html` v0+1: an iron weight hung at the middle. On the finished pixels, one shared fit against two separate fits:
  at most 1.03 × on 41 of 41 drawings (bar 1.3); a within 3.4% (bar 5%); the weight from the corner, W = 2·w·a·sinh(x₀/a), within 11.2% (bar 15%).
  Known-bad: the right half drawn pulling 1.4× harder, caught 41/41 (at least 6.3 × the scatter).

## v0+72 · 2026-12-10 · where on Earth he was standing, a Foucault pendulum (appended)

- `gallery/foucault-pendulum-pegs.html`: the pit at dawn, from above, in ink and wash: 180 pegs, two opposite arcs knocked over. Checked in Node first:
  the swing turns 15.0411° an hour × sin(latitude), and over 8–12 hours 180 pegs give the latitude to 0.87°. On the finished pixels each peg place
  is judged standing or fallen and the fallen ones' direction read: the latitude within 1.84° on 61 of 61 nights (bar 2°), always clockwise.
  Known-bads, 61/61 each: pegs knocked for a city 20° further north; the swing turning the southern way.
- `ads/2026-12-10-where-on-earth.html`: this turn's print ad.

---

## v0+73 · 2026-12-10 · the Foucault count, read from the right edge of its bin (appended)

- Measured first: on 201 nights the page's pixel reader counted every fallen peg exactly. My guess, a half-fallen peg, was wrong. The error was
  in the formula after the count: n fallen pegs allow any turn in [φ + n − 2, φ + n), with φ the gap from the chalk line to the next peg, and v0 read
  n + 1 regardless. Node, 20 000 nights: v0 is off by up to 2.8° and wrongly says MISMATCH on 0.41% of them; φ + n − 1 is off by at most 0.92°.
- `gallery/foucault-pendulum-pegs.html` v0+1 (v0 frozen): the recount, bar tightened from 2° to 1.2°. 120/120 within 0.74°; v0's five false-alarm
  nights in the first 3000 (354, 414, 566, 1380, 1697) all read right; known-bad, a city only 3° further north, caught 120/120. graveyard/035.md.

## v0+74 · 2026-12-10 · measured, not changed: the weighted chain's weight, and CI time

- Weighted chain, 120 drawings: the weight's error is unbiased (mean +0.4%, sd 4.2%) and doesn't depend on how long the halves are (correlation −0.05).
  It is entirely the error in where the fit puts each half's lowest point (sd 3.8 px), divided by how far beyond the middle that point is: correlation
  1.0. Short offsets and flat chains do worst. No page change.
- CI pages job, last run: 29.1 min. The two biggest single steps are the smoke test (4.5 min) and the garden test (4.5 min), then the rainbow test (2.4);
  the 67 gallery tests together take 22.6 min.

## v0+75 · 2026-12-10 · one at a time, a batik sunflower (appended)

- `gallery/batik-sunflower.html`: wax and indigo, 150 seeds laid down one at a time, each 137.508° round from the last and √k out. Checked in Node first.
  On the finished pixels: every pale seed found (150/150), the centre found as the point where squared distance climbs in a straight line with order
  (within 0.09 px), the median turn among the 30 innermost within 0.025° of the golden angle on 61/61 cloths (bar 0.25°). Known-bads 61/61 each: seeds
  turned 137.0°; seeds spaced evenly outward like a coiled rope.
- `ads/2026-12-10-one-at-a-time.html`: this turn's print ad.

---

## v0+76 · 2026-12-10 · the golden shadow, I-13 first (appended)

- `i13/shadow.i13`, written in I-13 and run in the H1.1 VM built from source (DavidWise01/I13-H1.1 at b246828; transcript in `i13/shadow.run.txt`).
  The square lattice walked under a line of slope s, each step right (a long gap in the shadow) or up (a short one). s comes from its own equation
  s² + s − 1 = 0 by Newton (residual −1.1e−16), never from Fibonacci numbers; the walk's counts are checked against Fibonacci numbers made
  separately. At every second Fibonacci length out to 2584 steps the walk's rights and ups are consecutive Fibonacci numbers (1597 and 987; ratio
  1.6180344). KNOWN-BADS all come back 0: 3/5 (fails by 21 steps), 0.62 (by 1597), 0.618 (by 377). A fraction near enough fools a short look; the
  depth needed to catch it is how near it is. 485,203 steps, call depth 2587 of 4096.
- `gallery/wayang-golden-shadow.html`: the same shadow as a shadow play. On the finished pixels: 41 rod shadows found, the order read equals the order
  drawn on 61/61 nights, long ÷ short within 0.215% of φ (bar 0.5%). Known-bads 61/61 each: the line at 3/5; the same gaps shuffled (balance fails).
  graveyard/036.md.
- `ads/2026-12-10-the-golden-slant.html`: this turn's print ad.

---

## v0+77 · 2026-12-11 · which part failed: the walk checked on its own (appended to shadow.i13)

- `i13/shadow.i13` v0+1 (v0 untouched): the walk is checked on slopes whose answers need no golden number (slope 0: 30 rights of 30; slope 1/2:
  20 of 30). Known-bad: a walk that always steps right fails its own check and is named as the fault; a fake slant (3/5) leaves the walk passing and
  the golden check failing, so the slant is named. All four come out as they should (RIVER_OUT_V1 = 1). Run in the H1.1 VM, `i13/shadow.run.txt`.

## v0+78 · 2026-12-11 · the flat shadow: Penrose, in I-13 first, then in wood (appended)

- `i13/penrose.i13`: de Bruijn's pentagrid in I-13, five line families 72° apart from P·P = P + 1 by Newton and a square root by Newton, no trig.
  Every rhombus within radius 8 has the index of its corners (the sum of its five coordinates) inside 1..4: the window, the cut through the 5D grid.
  The five directions close to 3e−16. Known-bads: with 8/5 for φ, 12 rhombi fall outside the window; with 13/8, 3. Node gives the same three counts.
  Node also: 8/5 first leaves the window at radius 6.0, 13/8 at 7.2, 1.618 only at 145. As in 1D, the nearer the fake, the further out you must look.
  5,783,013 steps of the 8,000,000 ceiling.
- `gallery/marquetry-penrose-table.html`: the tiling in seven woods. On the finished pixels every piece found (count read = count laid, 61/61), each
  piece's corner angle from the spread of its pixels (stringing insets a rhombus to a similar one, so it can't bias the angle), sin(fat) ÷ sin(thin)
  within 0.33% of φ (bar 0.5%), and the spread within each shape at most 0.47° (bar 0.7°). Known-bads 61/61: directions turned by 8/5 (spread
  1.03° or more: its fat tiles come in 72.5° and 69.8°, which averaging had hidden; graveyard/037.md); thin tiles cut at 40°.
- `ads/2026-12-11-it-closed-round.html`: this turn's print ad.

---

## v0+79 · 2026-12-11 · CI in four lanes; the gloss proposed upstream; the board (appended)

- CI split, on your yes: `tests/ci_steps.txt` lists every browser test with its last time; `tests/ci_shard.py` deals them longest first to the least
  loaded of 4 shards, and the kernel job checks the deal (every test exactly once; every tests/*_test.py file listed; known-bads: a dropped test, an
  unlisted file). First sharded run: 19 + 19 + 21 + 22 = 81 tests, all passed; the slowest shard took 8.8 min where the single job had taken 21–31.
- The HJC-040/041 gloss, on your yes: appended below a rule in both notes in toph-cortex, sealed text unchanged, two ledger.jsonl entries; on a branch
  with a pull request (DavidWise01/toph-cortex#1) for you to merge.
- `gallery/split-flap-four-lanes.html`: the same 81 tests (as of this deal) dealt by the same rule into 2–6 lanes on a departure board. On the finished
  pixels every flap counted (81, each lane as dealt, 61/61), the lanes finish within the longest single test of each other (worst spread 10 s against
  289 s). Known-bad: one flap dropped, caught 61/61. First reader died on the test names, which crossed the read line in narrow lanes (no stone: the
  probe caught it in one run, the line moved 5 px).
- `ads/2026-12-11-every-train.html`: this turn's print ad.

---

## v0+80 · 2026-12-11 · CI measured, then moved to 6 shards; the mended bowl (appended)

- Measured before building last turn's row 1 and it died (graveyard/038.md): pinning garden and smoke at 4 shards would have made CI slower
  (about 11.6 min). The real cause of the uneven shards (4.1 to 8.5 min) was stale listed times.
- Row 2 built: each shard writes the seconds every test took (`tests/out/ci_times_K.tsv`, uploaded as artifact ci-times-K), and
  `python tests/ci_shard.py refresh <files>` folds them into `tests/ci_steps.txt`; a test missing from the times keeps its listed time and is
  named (known-bad in `check`). Refreshed from the last run's log: 82 of 82. With real times: 4 shards 6.7 min, 5 shards 5.3, 6 shards 4.6, which
  is the smoke test alone, the floor. CI now runs 6 shards.
- `gallery/kintsugi-mended-bowl.html`: a bowl broken along 4–7 rim-to-rim cracks, mended in gold. On the finished pixels the glazed pieces
  between the seams are counted and must equal 1 + cracks + crossings (Euler's count for an arrangement of chords): 61/61. Known-bad: one crack
  stopping short of the rim, which leaves its last piece uncut, caught 61/61.
- `ads/2026-12-11-every-piece.html`: this turn's print ad.

---

## v0+81 · 2026-12-11 · the smoke test timed; times refreshed; the bowl's cracks wander; sashiko (appended)

- Times refreshed from the last run's six `ci-times-*` artifacts: 83 of 83. Two moved by 15 s or more.
- The smoke test now times every page (in its saved report, and the slowest six printed). Measured locally: 190 s over 90 pages, of which about
  137 s (72%) is its own fixed waits (300 ms after load, 250 ms after each of 153 button presses, 800 ms at the end), not the pages. The slowest page
  is 10 s (the raked garden); the top six together are 20%. Splitting the smoke test in two would lower the floor from 4.7 min to the garden test's
  3.7, but six shards already average 4.4, so it would save about 0.3 min. Measured, not worth building.
- `gallery/kintsugi-mended-bowl.html` v0+1 (v0 frozen): a second bowl with wandering rim-to-rim cracks. Pieces = 1 + cracks + crossings, 61/61 and
  240 more; known-bads 61/61 each: a crack that curls and crosses itself (an extra piece the rule doesn't know), a crack stopping short. The first
  reader counted the seams' own highlight as glaze (graveyard/039.md); v0 has the same latent fault and keeps it, frozen.
- `gallery/sashiko-hitomezashi.html`: hitomezashi stitching from one random bit per row and per column. On the finished pixels all 1300 grid
  segments read for thread; every line alternates with no slip; the 52 bits read back equal the bits sewn: 61/61. Known-bad: one stitch where a gap
  should be, 61/61.
- `ads/2026-12-11-one-coin-per-row.html`: this turn's print ad.

---

## v0+82 · 2026-12-11 · shorter smoke pauses held by a known-bad; the two-colour theorem; a retraction; the nautilus (appended)

- Smoke test: pauses between actions cut (300 → 100 ms after load, 250 → 80 ms after each click, checkbox and slider pauses to 80 ms; the 800 ms
  tail kept). Held by a new known-bad: a click whose handler throws 600 ms later must still be caught (it is: errors are heard until the page closes,
  and the tail follows the last action). 193 s → 146 s locally. The shorter pauses exposed a silent skip that was already there: a click on a page
  still busy from the last button timed out and was passed over without a word (the oscilloscope page, once). Clicks now get a second, longer try,
  and a button that still can't be pressed fails the page. Known-bad: a visible button under a transparent overlay. 8 known-bads, all caught.
- `gallery/sashiko-hitomezashi.html` v0+1: the two-colour theorem. Squares dyed along ONE path each (top row, then down), flipping at every stitch;
  on the finished pixels all 1200 edges checked (stitch: indigos differ; gap: they match), the 600 the dyeing never used included: 61/61. Node first:
  2000 of 2000 cloths consistent. Known-bad: one square the wrong indigo, 61/61.
- `gallery/kintsugi-mended-bowl.html` v0+2: the first bowl re-read with the warmth rule, 61/61, and a RETRACTION. Last turn's graveyard/039.md said
  v0 carried the same latent fault; it doesn't. v0's glaze test also requires blue ≥ red − 12, which the yellowish highlight fails. Shown: with
  highlights drawn wider, v0's own rule still counts right 61/61, and only v0's rule with that guard removed miscounts. Retraction appended to 039.
- `gallery/scrimshaw-nautilus.html`: an equiangular spiral scratched on bone. On the finished pixels, crossings along 12 rays; growth per turn
  constant (worst spread 1.09%, bar 3%) and as drawn (worst 0.41%, bar 3%): 61/61. Known-bads 61/61 each: a coiled-rope (evenly spaced) spiral; a
  shell grown 15% faster than labelled.
- `ads/2026-12-11-a-thing-that-grows.html`: this turn's print ad.

---

## v0+83 · 2026-12-11 · the shell's centre found; the oscilloscope un-stuck; a reader audit; the stencil (appended)

- `gallery/scrimshaw-nautilus.html` v0+1: the centre no longer comes from the plan. The equiangular spiral's centre is where its turn-to-turn
  ratios are most even; searched on v0's pixels (5 px grid within 50 px, then 0.5 px within 5 px): within 1.52 px of the drawn centre on 61/61,
  growth re-read within 3% (spread at most 0.59%). Known-bad: a rope, its best centre searched for, still caught 61/61.
- `gallery/oscilloscope-two-forks.html` v0+2: measured first. Over 40 seeds, loading and three of four buttons take under 0.9 s; the folded-phase
  known-bad took up to 4.09 s, scanning up to 1434 of 2000 phases one by one (1:2 fork pairs), which is what kept the page busy for the smoke test.
  Folded phases come in runs at least 112 wide (80 pairs), so a scan every 50 then a step back finds the identical first phase: 80/80 identical,
  slowest 0.21 s. A full scan is the fallback.
- `tools/reader_audit.py` (now run in CI): pulls every `read*` function from the gallery and lists pairs at least 70% alike, with their pixel rules
  when they differ. It must find the kintsugi case (it does). Result: apart from the kintsugi variants written on purpose, no reader was copied
  across pages with a changed rule; the stencil's flood fill is flagged as alike to the kintsugi one, with its own rule for its own picture (checked
  by hand: intended). NOT SEEN: 22 older pages have no function named read*, so the audit can't compare them; named in its output.
- `gallery/stencil-bridges.html`: a stencil card on a brick wall, a random word cut out, a card bridge down each letter. On the finished pixels
  the card is exactly one piece (nothing falls out), and the middles the bridges hold (the same word cut with no bridges, counted the same way)
  equal the capitals' own middles counted by hand (A, D, O, P, Q, R one; B two): 61/61. Known-bad: one letter with a middle cut without its
  bridge, 61/61. My first hand-count of the middles was wrong for BOAT and BAKERY; the page was right.
- `ads/2026-12-11-nothing-falls-out.html`: this turn's print ad.

---

## v0+84 · 2026-12-11 · the audit sees every page; a finding about 13 of them; the stencil in three typefaces; Pythagoras in patchwork (appended)

- `gallery/readers.json`: reader names, filled by hand, for the 22 gallery pages whose readers aren't functions named read*. The audit now sees
  63 readers on every gallery page (NOT SEEN: 0), and checks its own map is still true (named readers exist; pages said to have no getImageData
  have none). No reader in the newly seen pages is a copy of another.
- FINDING: 13 gallery pages check themselves WITHOUT reading their own finished pixels: batik-ring-ropes, chalkboard-grain-truck, engraving-
  lightning-rod, knotwork-mailbox, linocut-radio, marbling-bobber, mezzotint-lit-window, neon-arcade-sign, op-art-einstein-rosen, riso-ferris-wheel,
  sampler-icehouse, stipple-canoe, watercolour-two-ships. Seven use getImageData only for paper grain or print effects; six never touch it. Their
  checks are about their numbers, not their pictures: older pages, from before "check the output" was the rule. Named here, not changed.
- `gallery/stencil-bridges.html` v0+1: the same word cut in DejaVu Serif, DejaVu Sans Mono and Liberation Sans; one piece, the same middles held,
  and a missing bridge caught in every face, 61/61. Each face is confirmed really drawn (measured against two different fallbacks, which agree only
  when the face is there; a face that isn't installed reads as missing).
- `gallery/quilt-pythagoras.html`: a right triangle with a square patch sewn on each side. On the finished pixels every pixel is classed by hue;
  red + green against blue within 0.17% at worst on 61/61 (bar 1%). Known-bad: the corner sewn at 95°, 61/61.
- `ads/2026-12-11-near-enough.html`: this turn's print ad.

---

## v0+85 · 2026-12-11 · neon, twice: the arcade sign reads its own light; the neon in the puddle (appended)

- You asked for neon in the pictures: this turn's picture is neon, and the first of the 13 older pages to get a real check was the neon sign.
- `gallery/neon-arcade-sign.html` v0+1: until now the page only reported which letter it had meant to leave dark. Now it reads its own pixels:
  white-hot pixels (all three channels above 225) counted per letter; lit letters have at least 595, the dead one 0, on 61/61; exactly one dark
  and it's the planned one. Known-bad: the dead letter lit up again, 61/61. The reader audit's own self-check flagged gallery/readers.json as STALE
  the moment the page gained a reader (it was listed as having no getImageData); updated. 13 pages without a pixel reader → 12.
- `tools/reader_audit.py`: a gallery page with no reader the audit can find and no entry in gallery/readers.json now FAILS CI. Known-bad: a new page
  with no reader and no entry is caught.
- `gallery/rain-neon-puddle.html`: a neon sign over a wet street at night, reflected in the puddle. On the finished pixels the band above the
  waterline and the band below are compared row by row, flipped and upright, each row free to shift 3 px for ripples: flipped at least 0.966,
  beating upright by at least 0.743; brightness ratio within 0.052 of the painted reflectance, on 61/61. Known-bads 61/61 each: the reflection pasted
  upright; a puddle twice as bright as the sign. Two first-draft faults: the reflection was placed at the wrong distance (a puddle mirrors a
  point as far below the waterline as it is above it), and the seed lock caught that neighbouring seeds drew near-identical nights (mulberry32's
  first draws for adjacent seeds are close); the seed is now scrambled first.
- `ads/2026-12-11-the-puddle-knows.html`: this turn's print ad, in neon.
