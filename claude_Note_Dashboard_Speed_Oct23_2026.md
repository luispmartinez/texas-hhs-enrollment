# Note: Dashboard speed on Tableau Public (Oct 23, 2026)
Addendum to `claude_Session_Summary_Oct22_2026.md`. Covers the "working on it" wait on the published HHSC anomaly detector.

## Finding
**Every parameter change takes about 16 seconds** on Tableau Public (month, group or method click alike). First load and hovers are fast. Cutting rows did not help. The leading hypothesis is a fixed cost per layer (41 layers, about 0.4 s each); this is **not yet proven**.

## Measurements (Chrome DevTools, incognito, Disable cache on)
| What | Time |
|---|---|
| Page load | about 1.07 s (DOMContentLoaded about 0.5 s) |
| Viz startup request | about 1.0 s |
| Hover (`hit-test-scene`, `render-tooltip-server`) | 77 to 307 ms |
| **Click on the real viz** (`select-region-no-return-server`) | 16.43, 16.66, 16.60, 16.53, 15.97 s |
| **Click on the test viz** (103,496 rows, map outlines for six of seven groups removed) | 15.45, 19.79, 16.88 s |

The Network tab's "Finish" figure is cumulative and is not a load time; read the per-request Time column instead. The whole page transfers about 6.7 MB, mostly Tableau Public's own scripts.

**How to repeat it:** DevTools, Network tab (behind the `>>` if the panel is narrow), type filter **All** (not "Other"), text filter `select`, clear the log with the 🚫 icon, click once, read the `select-region-no-return-server` time. The request names suggest Tableau Public renders the sheet on the server (an inference, not confirmed).

**Not usable:** the workbook optimizer on free Tableau Desktop fails with "Cannot read properties of undefined (reading 'apply')", so there is no per-layer report.

## What was ruled out
- **Row count.** Canvas CSV sizes: 201,636 (original), 174,482 (current, lettering at `steps=2`), 103,496 (test file with the county outlines stored once). Clicks took the same time at 103,496 rows as at the full size. The planned map rewrite (store outlines once, color by a CASE on `p.Group`; saves 70,986 rows) would therefore **not** speed up clicks and was set aside.
- **Lettering resolution.** `steps=1` saves only about 13,600 rows and makes round letters visibly faceted; keep `steps=2`.
- Hiding unused fields in the extract: tried, result not reported; expected to shrink the file, not speed up clicks.

## Hypothesis and next test
Each of the 41 layers is its own query with its conditions baked into row-level calcs, so the click cost may scale with layer count, not data. **Test (about 25 min):** in a copy of the workbook, delete these ten fully static layers: `card`, `box_card`, `rule`, `band`, `band_text`, `trend_hint`, `moves_axis`, the 'small' text layer on `moves_text`, and the `box_step` and `box_hint` text layers. Publish under a throwaway title, time three clicks, and note whether the "working on it" box still appears.

| Result | Meaning | Action |
|---|---|---|
| About 12 s or less | about 0.4 s per layer; layers matter | Build the background image (below), then consider merging layers |
| Still about 16 s | cost is fixed per click | Stop; ship as is |

## If the layer test pays off
1. **Background image, not floating.** Python draws the ten static layers into one 1300 x 1330 PNG (ideally 2x for retina), from the same fonts and coordinates. In the sheet: Map, Background Images, X = Longitude, Y = Latitude, Left 0, Right 21.6667, Bottom 0, Top 22.1667; base map off. Bonus: text in the image no longer depends on viewers having Open Sans. Check with a tiny test that the image is embedded on publish. 41 layers become about 31.
2. **Merge text layers by font size** (7 sizes: 9, 10, 11, 12, 13, 15, 28 pt; color from a field). Needs changes to the calc generator and canvas builder. About half a day.
3. **Merge filled shapes that differ only by color.** Borders and opacity are per layer, so many cannot merge. Fiddly; do last or skip.
Best case about 20 layers and clicks near 8 to 10 s (estimate). Whether 8 s avoids the "working on it" box is unknown.

## If the test says no (or time runs short)
Ship the current version. Record a 30 to 40 s screen capture of the desktop version (`Cmd+Shift+5`, no delay there), send it with the full-dashboard PNG, and say plainly that interactions take about 15 seconds to refresh on Tableau Public. Outreach timing follows the Oct 22 summary (paused for the HHSC posting until the written exercise is submitted).

## Cleanup still owed
- Delete the throwaway viz "HHSC speed test" (`HHSCMedicaidCHIPEnrollment_speed_test`) from the Tableau Public profile; its map is wrong for six of seven groups.
- Delete `~/TableauData/Texas HHS Enrollment/hhs_canvas_test.csv`.
- The speed-test workbook copy `Enrollment_test` can go too.

## Update 2026-12-19: superseded by the one-calculation rebuild
The hypothesis held, and layers were the cost. The v2 dashboard is one Polygon mark, one `GEOM = MAKEPOINT([lat],[lon])`, all shapes and text as glyph polygons, and a `Show` filter for visibility. **Click time on Tableau Public: median 1.58 s, range 1.26 to 1.79 s (13 clicks, `select-region-no-return-server`), down from about 9.8 s after layer cuts and about 16 s originally.**

What changed in the notes above:
- **Row count now matters, through marks per view.** v2 has 4,275,546 rows in the CSV (about 709 MB) and draws about 64k marks per view (default view 63,722). Total rows did not slow clicks; Tableau Public accepted the file.
- **The layer-cutting list is the default design.** No per-layer calcs, no merge-by-font-size project, no background image. Static text is glyph rows too.
- **Gone:** the roughly 8 s floor, the parked ideas, and `PX_PER_PT = 1.32` for glyph text.
- **Point Order on Path is universal.**
- **Parameter-dependent color** becomes precomputed row copies behind the `Show` filter.
- **Still valid:** the Network-tab method (filter `select`, Disable cache, read the per-request Time column), and clicks are nearly all server wait.
- **Gotchas found on the way:** blank CSV cells load in Tableau as Null, so `Show` wraps each state column in `IFNULL`. Parameter text is case-sensitive. Color must be sorted by `Z` (Minimum, ascending) or the ground paints over everything.
