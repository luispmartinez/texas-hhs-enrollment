# Texas Medicaid and CHIP Enrollment Anomaly Detector (v2)
**Live dashboard:** [Texas Medicaid and CHIP Enrollment Anomaly Detector](https://public.tableau.com/app/profile/luis.pablo6724/viz/TexasMedicaidandCHIPEnrollmentAnomalyDetector/TEXASMEDICAIDCHIPEnrollment)

Data: HHSC Healthcare Statistics, hhs.texas.gov. Independent analysis of public data, not an HHSC product.
![Screenshot of the dashboard](screenshots/TEXASMEDICAIDCHIPEnrollment.png)
![Screenshot with a county picked](screenshots/TEXASMEDICAIDCHIPEnrollmentCounty.png)
## The idea
Medicaid and CHIP enrollment in Texas fell 5.5% in October 2023. That is 284,314 people in one month.
Mean and SD scored it -1.94 and missed it. Median and MAD scored it -22.10 and caught it.
Pick a group. Pick a method. Click a flagged month. The four panels show how the flag was made: look back, find the center, measure the spread, score the month.
## How it's built
HHSC files → prep_enrollment.py → explore_hhs_enrollment.py → build_hhs_canvas_v2.py → canvas CSV → Tableau
1. `explore_hhs_enrollment.py` and `build_hhs_flag_detail.py` write the stage-2 files: monthly caseload, scores and flags for 7 groups x 130 months x 2 methods, group moves, county shares.
2. `build_hhs_canvas_v2.py` writes `hhs_canvas_v2.csv`, 4,275,546 rows. Every shape and every letter is a polygon. Tableau draws the geometry.
3. Tableau: `GEOM = MAKEPOINT([lat],[lon])`. Polygon mark, Point Order on Path, Poly Id on Detail, Color sorted by Z (Minimum, ascending).
4. Interaction: four string parameters (`p.Group`, `p.Month`, `p.Method`, `p.County`). Four Change Parameter actions. Each reads a click calc that hands back the current parameter when the mark is not its kind, so one click never resets another choice.
5. `Show` calc filters rows to the picked state. Blank cells load as Null, so every state column is wrapped in `IFNULL`.
6. Cards instead of tooltips: the county card, the trend readout, the who-moved columns. Tooltips are off.
7. Color map: 31 hexes. Palette merged first, then `fix` after the first save.
8. Axes fixed at longitude -10.8333 to 10.8333 and latitude -10.4167 to 10.4167 (120 px per degree). Page background `#0A0C10`.
## How the flag works
Look at the 12 months before. Find the typical change (the median). Measure the usual wobble (1.4826 x MAD, or the standard deviation). Score the month: gap divided by spread. Past plus or minus 3 is flagged. "Larger moves" also needs a gap of 0.30 points or more.
## Numbers
| Metric | Value |
|---|---|
| Canvas | 1300 x 1250 px |
| CSV rows | 4,275,546 (about 709 MB) |
| Marks per view | about 64k (default view 63,722) |
| Colors | 31 |
| Click, v2 | median 1.58 s (13 clicks, range 1.26 to 1.79 s, Tableau Public, Chrome, Disable cache) |
| Click, v1 | about 9.8 s after layer cuts, about 16 s at first |
## What I learned
- One calculation beats forty-one layers. Layers were the cost, not rows.
- Total rows did not slow the click. Marks per view did the work.
- Blank CSV cells arrive in Tableau as Null. Wrap them in `IFNULL`.
- Parameter text is case-sensitive. "All groups" is not "All Groups".
- Fail-loud asserts caught bad rows, units (percent against fraction) and text that ran under the tiles before Tableau saw them.
## Files
- `build_hhs_canvas_v2.py` ... writes `hhs_canvas_v2.csv`, the preview PNGs, `hhs_palette.tps` and `hhs_color_map.xml`.
- `hhs_groups.py` ... group labels, method labels and the no-county value.
- `fonts/` ... Inter and Inter Tight (OFL).
- `screenshots/` ... the published dashboard, default view and with a county picked.
- `claude_Note_Dashboard_Speed_Oct23_2026.md` ... the speed notes, with the 2026-12-19 update.
- `HHSC Rebuild Plan 2026-12-19.md` ... the plan and the decisions.
- `raw/` ... not committed. Data from HHSC Healthcare Statistics.
