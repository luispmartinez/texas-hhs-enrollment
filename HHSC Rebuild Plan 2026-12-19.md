# HHSC dashboard rebuild: plan (written 2026-12-19, start 2026-12-20)

**Goal:** replace the 14+2 layer HHSC dashboard with a true one-calculation build (one Polygon mark, one GEOM, all text as glyph polygons, as in wk49 and wk50), in the new "E, Modern control room" design. Target click time 1 to 2 s (today about 9.8 s).

**Revised 2026-12-19 (after checking wk49 and wk50):** both use one Polygon mark, one `MAKEPOINT` calc and glyph text, at about 1.1 s per click (61.7k and 136.5k rows). The earlier "hybrid with a Text layer" was a hedge on total file size only. One calc is the default. A Text layer is a fallback if the finished CSV is too big.

**Design:** sketch E on the canvas "HHSC dashboard redesign sketches" (https://claude.ai/artifact/3z2SWHtLfBQ2UbbZZ1zPN4). 1300 x 1250. Group picked by clicking a "Who moved" row (All groups row on top). Method is one 3-segment control in the teaching box header. The four-step "How the flag works" box keeps its wording.

**Method (one calc):** one `GEOM = MAKEPOINT([lat],[lon])` polygon layer for all shapes and all text (Point Order on Path, Poly Id on Detail), one hex per row, palette sorted by Z. Static text goes in the background image. Headers stay as header-image sheets. Visibility through a `Show` filter, as in wk48. Parameter-dependent colors become precomputed row copies behind the filter. About 56k marks per view. Total CSV size is the open question: about 127 bytes per row, so 6.1M rows (steps=1) is roughly 780 MB and 10.3M (steps=2) roughly 1.3 GB. Publish size limit and extract behavior not yet checked.

**Keeping total rows down:** do not draw a glyph copy of every string for every state. Static and near-static text go in the background image. Test the two heavy dynamic blocks last (teaching-box text about 5.3M rows, county detail about 4.0M).

## Decisions needed before Phase 1
1. **Font.** E uses Inter Tight and Inter. The toolkit has Anton, Barlow Condensed and Open Sans. Drop Inter and Inter Tight (OFL) into `texas-hhs-enrollment/fonts/`, or fall back to Open Sans for the glyph text.
2. **Trend gradient. DECIDED: flat tint** (one hex, line color at about 15% blended into the ground). Optional last-step polish after the timing test: 3 stacked bands.
3. **Other group states.** Sketch draws only All groups. Build reads the real numbers per group, so no design work needed. Check the long names fit.

## Phases and time (about 13 to 14 h, 2 to 3 sessions)
| # | Phase | Output | Est. |
|---|---|---|---|
| 0 | Setup: connect folders, `HHS_OUT` env, copy `build_hhs_canvas.py` to a v2 file, add fonts | v2 script runs on old data | 0.5 h |
| 1 | Layout and color/layer table: E's constants (cards, tiles, panels), palette hexes with Z order, dim and active copies | `hhs_layers.py` table | 2 h |
| 2 | Shapes to polygons on `toolkit/canvas_helpers`: cards, tiles, trend area/line/dots, panel dots and band, who-moved bars, segmented control, map and counties | `hhs_canvas_v2.csv` plus preview PNG | 3 h |
| 3 | Text: static text into background image, header images, dynamic text as glyph rows (steps=1), per-group notes. Check total CSV size here. | text rows and images | 1.5 h |
| 4 | `Show` filter and click fields: group rows (full-width hit-boxes), method segments, month flags, county | action map | 2 h |
| 5 | Tableau: `colour_step.py merge` and `fix`, GEOM calc, actions, sizes | working workbook | 1.5 h |
| 6 | Test and measure: Network tab click timing, all groups and methods, county, month | timing table | 1.5 h |
| 7 | Republish, README, speed notes update | live dashboard | 1 h |

## Added 2026-12-19: score tiles follow the selected month
In v1 the two score tiles were fixed at Oct 2023 while the trend and teaching box followed the clicked month. In v2 the tiles reflect the selected month and group (the median tile follows the picked method's month, mean and SD tile likewise). Build change only (Stage 3, Phase 3): tile numbers and flag chips become per (group, month) rows tagged `group` and `sel_month`. No explore change: `hhs_flag_summary_stage2.csv` already holds a score for every group, month and method (7 x 130 x 2 = 1,820 rows). Keep the tile labels static in the background image to save glyph rows.

## Gates
- **End of Phase 2:** preview PNG next to sketch E. Fix drift before any Tableau work.
- **End of Phase 3:** total CSV size. If too big to publish, cut rows (steps=1, fewer per-state strings, more text into images). Only then add a Text layer as a fallback.
- **End of Phase 6:** median click at or under 2 s. If so, ship. If not, cut marks per view (move `notes_text` into the per-group header images first, about 20k rows).

## Risks
- Hit-boxes for the tiny Aged and Breast rows must be full width.
- Total CSV rows versus per-view marks: only marks per view are known to drive click time. Whether click time stays flat at several million total rows is untested.
- Tableau Public cap 15M extract rows (6.1M to 10.3M stays under it). Publish size limit not checked.

## Changes to the old speed notes
Row count now matters through marks per view. The layer-cutting list becomes the default design. The roughly 8 s floor and parked ideas go away. `PX_PER_PT = 1.32` goes away for glyph text. Point Order on Path is universal. Still valid: the Network-tab measurement method, and clicks are nearly all server wait.

## Cost-spike numbers (for reference)
Rows left on main sheet 137,154 of 196,907. Per-view marks with glyph text: median about 56k, range 49.8k to 61.6k, worst about 79k with a county picked. All-glyph CSV about 10.3M rows at steps=2.
