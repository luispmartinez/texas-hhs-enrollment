"""
build_hhs_canvas_v2.py   (Stage 3, v2: ONE calculation, ONE Polygon mark, glyph text)

FIRST SCRIPT. Sections 0 to 2 of toolkit/canvas_template.py, plus the first drawn layers so you can LOOK before Tableau:
page, cards, tiles, segmented control, teaching-box panels (empty), headline and tile text as glyph polygons.
NOT in this script yet (Phase 2 to 4): trend area/line/dots, panel dots/band, who-moved rows, map, Show/click columns.
Static text (kicker, subtitle, captions, notes) goes into the background image, not here. Dynamic text comes in Phase 3.

Design: sketch E "Modern control room" (1300 x 1250). Plan: project doc "HHSC Rebuild Plan 2026-12-19".
Run from this folder:   python3 build_hhs_canvas_v2.py
On the Cowork shell:    HHS_OUT="$HOME/mnt/Texas HHS Enrollment" python3 build_hhs_canvas_v2.py
Writes: OUT/canvas_v2/hhs_canvas_v2.csv, OUT/canvas_v2/preview_base.png, OUT/hhs_palette.tps, OUT/hhs_color_map.xml.
It never touches hhs_canvas.csv (the live build).
"""

# 0  CONFIG
import os, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
TOOLKIT = Path(os.environ.get("TOOLKIT", HERE.parent / "makeover-monday-2026" / "toolkit"))
assert TOOLKIT.exists(), f"toolkit not found: {TOOLKIT} (set TOOLKIT=...)"
sys.path.insert(0, str(TOOLKIT))
sys.path.insert(0, str(HERE))
from stage_helpers import write_atomic, lock
from canvas_helpers import Canvas, blend, luminance, contrast, z_levels, z_by_color
from title_glyphs import TitleFont

OUT = Path(os.environ.get("HHS_OUT", Path.home() / "TableauData" / "Texas HHS Enrollment"))
assert OUT.exists(), f"Stage 2 folder not found: {OUT} (set HHS_OUT=...)"
CANVAS_OUT = OUT / "canvas_v2"
CANVAS_OUT.mkdir(exist_ok=True)

# Stage 2 hand-off files. Row counts are typed by hand (from wc -l minus the header). Do NOT use load_tables here:
# this folder also holds the old canvas and other csv files, and load_tables fails on any file it does not expect.
EXPECT_ROWS = {"hhs_group_trend_stage2": 1001, "hhs_monthly_stage2": 143, "hhs_flag_summary_stage2": 1820, "hhs_group_moves_stage2": 858, "hhs_flag_baseline_stage2": 10920}
S2 = {}
for stem, n in EXPECT_ROWS.items():
    S2[stem] = pd.read_csv(OUT / f"{stem}.csv")
    assert len(S2[stem]) == n, f"{stem}.csv: {len(S2[stem])} rows, expected {n}"
FS = S2["hhs_flag_summary_stage2"]


def pick(group, month, method):
    r = FS[(FS.group == group) & (FS.month == month) & (FS.method == method)]
    assert len(r) == 1, f"{group} {month} {method}: {len(r)} rows"
    return r.iloc[0]


MAD, SD = pick("All groups", "2023-10-01", "median_mad"), pick("All groups", "2023-10-01", "mean_sd")
lock("oct23 median center", round(float(MAD["center"]), 6), 0.527595, tol=1e-6)
lock("oct23 median spread", round(float(MAD["spread"]), 6), 0.274183, tol=1e-6)
lock("oct23 median score", round(float(MAD["score"]), 2), -22.10, tol=0.005)
lock("oct23 median flag", bool(MAD["flag"]), True)
lock("oct23 mean score", round(float(SD["score"]), 2), -1.94, tol=0.005)
lock("oct23 mean flag", bool(SD["flag"]), False)
MINUS = "\u2212"
fmt = lambda v: f"{v:.2f}".replace("-", MINUS)
fmt_pct_ = lambda v: f"{v * 100:+.1f}%".replace("-", MINUS)       # a fraction as a signed percent

W, H_PX = 1300, 1250
DEG_PX = 60                                           # same unit as the old build (UNIT = 60); defined here once
assert W / 2 / DEG_PX < 180 and H_PX / 2 / DEG_PX < 90

FONT_DIR = HERE / "fonts"
FONT_FILES = {"head": "InterTight-ExtraBold.ttf", "h2": "InterTight-Bold.ttf", "h3": "InterTight-SemiBold.ttf",
              "body": "Inter_18pt-Medium.ttf", "body_b": "Inter_18pt-SemiBold.ttf"}
for f in FONT_FILES.values():
    assert (FONT_DIR / f).exists(), f"font missing: {FONT_DIR / f}"
F = {k: TitleFont(FONT_DIR / v, steps=2) for k, v in FONT_FILES.items()}      # steps=2: curve segments per glyph curve
for k, fnt in F.items():                                                       # every glyph this script draws must exist
    for ch in "0123456789" + MINUS + "\u00b1.,:% abcdefghijklmnopqrstuvwxyz":
        fnt.width(ch, 10)

# 1  PALETTE, derived colours, z-stack (back to front)
P = dict(ground="0A0C10", card="11141B", panel="171B25", ink="F2F4F8", muted="8A93A6", dim="5A6376",
         acc="7AA2FF", line="9DB8FF", flag="FF5D73", up="4ADE9A", band="FFC857", dot="A9B7D6")
hair = blend(P["ink"], P["card"], .07)                # hairlines on a card
tint = blend(P["acc"], P["card"], .15)                # FLAT tint under the trend line (decided: no gradient)
tile_flag = blend(P["flag"], P["card"], .14)          # the flagged tile
chip_plain = blend(P["ink"], P["card"], .06)
chip_flag = blend(P["flag"], tile_flag, .20)
sel_fill = blend(P["acc"], P["card"], .12)            # the picked who-moved row
teach_ring = blend(P["acc"], P["ground"], .28)        # the 1.5 px ring round the teaching card (drawn under the card)
inc = blend(P["ink"], P["card"], .04)                 # the HHS-incomplete block at the right end of the trend
glow = blend(P["flag"], P["card"], .22)               # halo round a selected or flagged month
band_tint = blend(P["band"], P["panel"], .16)         # the normal range in a teaching panel
ink_ring = "F2F4F9"                                   # NUDGED from ink: the ring round the selected dot must sit BELOW the flag fill
on_acc = "0A0C11"                                     # NUDGED from ground: same hex at two distant levels would be "split"
seg_hit = "171B26"                                    # NUDGED from panel: the invisible click areas of the method segments sit just above the track
hit = "11141C"                                        # NUDGED from card: the invisible click area of a who-moved row sits just above the card
QS = [blend(P["line"], P["panel"], t) for t in (.20, .38, .56, .74, .92)]     # county steps Q1..Q5, low to high share

assert contrast(P["ink"], P["card"]) >= 12
assert contrast(P["muted"], P["card"]) >= 4.5 and contrast(P["muted"], P["ground"]) >= 4.5 and contrast(P["muted"], P["panel"]) >= 4.5
assert contrast(P["flag"], tile_flag) >= 4.5
assert contrast(on_acc, P["acc"]) >= 7
assert contrast(P["ink"], P["ground"]) >= 12
assert contrast(P["line"], P["card"]) >= 3 and contrast(P["dot"], P["panel"]) >= 4.5 and contrast(P["band"], P["panel"]) >= 3
assert contrast(P["flag"], P["panel"]) >= 3 and contrast(P["flag"], P["card"]) >= 3 and contrast(hair, P["card"]) >= 1.05

STACK = [("ground", P["ground"]), ("teach_ring", teach_ring), ("card", P["card"]), ("hit", hit), ("inc", inc), ("hair", hair), ("panel", P["panel"]), ("seg_hit", seg_hit),
         ("tint", tint), ("q1", QS[0]), ("q2", QS[1]), ("q3", QS[2]), ("q4", QS[3]), ("q5", QS[4]), ("band_tint", band_tint), ("tile_flag", tile_flag), ("chip_plain", chip_plain), ("chip_flag", chip_flag),
         ("sel_fill", sel_fill), ("glow", glow), ("acc", P["acc"]), ("dim", P["dim"]), ("muted", P["muted"]), ("line", P["line"]),
         ("band", P["band"]), ("dot", P["dot"]), ("up", P["up"]), ("ink_ring", ink_ring), ("flag", P["flag"]), ("ink", P["ink"]),
         ("on_acc", on_acc)]
HEX = dict(STACK)
assert len({h for _, h in STACK}) == len(STACK), "two stack entries share a colour: nudge or merge"
Z = z_levels(STACK)
Z_BY_COLOR = z_by_color(STACK)
EXPECTED_LEVELS = 31
assert len(STACK) == EXPECTED_LEVELS

# 2  LAYOUT (heights typed once; tops chained; the total must equal H_PX)
SIDE, GAP, TEACH_PAD = 32, 16, 26
PAD_T, BAR_H, HERO_H, TREND_H, TEACH_H, BOTTOM_H, NOTES_H, PAD_B = 30, 24, 146, 214, 300, 392, 40, 24
y = PAD_T
BAR_Y0 = y;    y += BAR_H + GAP
HERO_Y0 = y;   y += HERO_H + GAP
TREND_Y0 = y;  y += TREND_H + GAP
TEACH_Y0 = y;  y += TEACH_H + GAP
BOT_Y0 = y;    y += BOTTOM_H + GAP
NOTES_Y0 = y;  y += NOTES_H
assert y + PAD_B == H_PX, f"layout adds up to {y + PAD_B}, not {H_PX}"
TREND_BOX = (SIDE, TREND_Y0, W - SIDE, TREND_Y0 + TREND_H)
TEACH_BOX = (SIDE, TEACH_Y0, W - SIDE, TEACH_Y0 + TEACH_H)
MOVES_BOX = (SIDE, BOT_Y0, 684, BOT_Y0 + BOTTOM_H)
MAP_BOX = (684 + GAP, BOT_Y0, W - SIDE, BOT_Y0 + BOTTOM_H)
TILE_W, TILE_H, TILE_GAP = 226, 124, 12
TILE2 = (W - SIDE - TILE_W, HERO_Y0, W - SIDE, HERO_Y0 + TILE_H)
TILE1 = (TILE2[0] - TILE_GAP - TILE_W, HERO_Y0, TILE2[0] - TILE_GAP, HERO_Y0 + TILE_H)
COL_GAP = 36
COL_W = (W - 2 * SIDE - 2 * TEACH_PAD - 3 * COL_GAP) / 4
STEP_CY, PANEL_DY, PANEL_H, CAP_DY = 93, 119, 92, 223
TY_P0 = TEACH_Y0 + PANEL_DY                            # top of the four teaching panels
assert CAP_DY + 3 * 18 + 20 <= TEACH_H, "teaching captions would leave the card"
for box in (TREND_BOX, TEACH_BOX, MOVES_BOX, MAP_BOX, TILE1, TILE2):
    assert 0 <= box[0] < box[2] <= W and 0 <= box[1] < box[3] <= H_PX
assert MOVES_BOX[2] < MAP_BOX[0] and TILE1[2] < TILE2[0]
base_for = lambda cy, px: cy + 0.365 * px             # baseline of text whose cap height is centred on cy (Inter, Inter Tight)

# 3  LAYERS
cv = Canvas([n for n, _ in STACK])
CHUNKS = []


def flush():
    """Move the rows built so far into a DataFrame and empty the list: millions of row dicts will not fit in memory at once."""
    if cv.rows:
        CHUNKS.append(pd.DataFrame(cv.rows))
        cv.rows.clear()


def rr(key, box, r, layer, n=6):
    cv.round_rect(key, *box, r, layer, n=n, color=HEX[layer])


def txt(font, key, s, x, base, px, layer, tracking=0.0, align="left", max_w=None):
    if max_w is not None:
        assert F[font].width(s, px, tracking) <= max_w, f"text too wide ({F[font].width(s, px, tracking):.0f} > {max_w}): {s}"
    cv.glyph_rows(F[font], key, s, x, base, px, layer, tracking=tracking, align=align, color=HEX[layer])


# page and cards
cv.rect("page", 0, 0, W, H_PX, "ground", color=HEX["ground"])
cv.rect("bar_mark", SIDE, BAR_Y0 + BAR_H / 2 - 5, SIDE + 10, BAR_Y0 + BAR_H / 2 + 5, "acc", color=HEX["acc"])
rr("card_trend", TREND_BOX, 22, "card")
tx0, ty0, tx1, ty1 = TEACH_BOX
rr("teach_ring", TEACH_BOX, 22, "teach_ring")
rr("card_teach", (tx0 + 1.5, ty0 + 1.5, tx1 - 1.5, ty1 - 1.5), 20.5, "card")
rr("card_moves", MOVES_BOX, 22, "card")
rr("card_map", MAP_BOX, 22, "card")

# headline: two tones, two lines (Inter Tight ExtraBold 44 px)
HEAD_PX, HEAD_TRACK, HEAD_BASE1 = 44, -1.4, HERO_Y0 + 38
HEAD_LEAD = 46
l1, l2a, l2b = "Median and MAD caught all three", "drops. ", "Mean and SD caught none."
# (the headline is drawn per group in section 3g)


def tile(key, box, label, value, sub, flagged):
    x0, y0, x1, y1 = box
    rr(f"{key}_bg", box, 20, "tile_flag" if flagged else "card")        # unflagged tile = card colour (the ground shows its edge)
    ink = "flag" if flagged else "ink"
    txt("body", f"{key}_label", label, x0 + 18, y0 + 28, 12, "muted", max_w=TILE_W - 36)
    txt("h2", f"{key}_value", value, x0 + 18, y0 + 73, 44, ink, -1.0, max_w=TILE_W - 36)
    cw = F["body_b"].width(sub, 11) + 18
    assert cw <= TILE_W - 36, f"chip too wide: {sub}"
    rr(f"{key}_chip", (x0 + 18, y0 + 88, x0 + 18 + cw, y0 + 109), 10.5, "chip_flag" if flagged else "chip_plain", n=4)
    txt("body_b", f"{key}_sub", sub, x0 + 27, base_for(y0 + 98.5, 11), 11, ink)


rr("tile1_bg", TILE1, 20, "card")          # static base for both tiles; a flagged tile gets its tint on top, per group and month (section 3e)
rr("tile2_bg", TILE2, 20, "card")

# teaching box: segmented control (method), four step badges and four empty panels
METHODS = ["Mean and SD", "Median and MAD, all flagged", "Median and MAD, larger moves"]
ACTIVE = 1
SEG_PX, SEG_PAD = 12.5, 16
seg_w = [F["body_b"].width(m, SEG_PX) + 2 * SEG_PAD for m in METHODS]
seg_x1 = tx1 - TEACH_PAD
seg_x0 = seg_x1 - sum(seg_w) - 8 - 2 * (len(METHODS) - 1)
seg_y0 = ty0 + 22
rr("seg_track", (seg_x0, seg_y0, seg_x1, seg_y0 + 40), 20, "panel")
SEG_POS, x = [], seg_x0 + 4
for w in seg_w:
    SEG_POS.append((x, w))
    x += w + 2
assert abs(x - 2 + 4 - seg_x1) < 1e-6, "segmented control does not end at the card edge"
for i, (m, (sx, w)) in enumerate(zip(METHODS, SEG_POS)):             # invisible click area, always drawn
    cv.round_rect(f"seg_hit_{i}", sx, seg_y0 + 4, sx + w, seg_y0 + 36, 16, "seg_hit", n=6, color=HEX["seg_hit"], click=m, mode="method")
for k, lab in enumerate(METHODS):                                    # one state per method: the picked segment is the blue pill with dark text
    for i, (m, (sx, w)) in enumerate(zip(METHODS, SEG_POS)):
        on = i == k
        if on:
            cv.round_rect(f"seg_on|{lab}", sx, seg_y0 + 4, sx + w, seg_y0 + 36, 16, "acc", n=6, color=HEX["acc"], method=lab, click=m, mode="method")
        lay = "on_acc" if on else "muted"
        cv.glyph_rows(F["body_b"], f"seg_t|{lab}|{i}", m, sx + SEG_PAD, base_for(seg_y0 + 20, SEG_PX), SEG_PX, lay, color=HEX[lay],
                      method=lab, click=m, mode="method")
STEPS = ["Look back", "Find the center", "Measure the spread", "Score the month"]
for i, s in enumerate(STEPS):
    cx0 = tx0 + TEACH_PAD + i * (COL_W + COL_GAP)
    cv.disc(f"step_dot_{i}", cx0 + 14, ty0 + STEP_CY, 14, "acc", n=24, color=HEX["acc"])
    txt("h2", f"step_n_{i}", str(i + 1), cx0 + 14, base_for(ty0 + STEP_CY, 13), 13, "on_acc", align="center")
    txt("h3", f"step_t_{i}", s, cx0 + 38, base_for(ty0 + STEP_CY, 14), 14, "ink", max_w=COL_W - 38)
    rr(f"panel_{i}", (cx0, ty0 + PANEL_DY, cx0 + COL_W, ty0 + PANEL_DY + PANEL_H), 14, "panel")

# 3b  PHASE 2: the trend card and the four teaching panels. SHAPES ONLY (text is Phase 3; Show/click rules are Phase 4).
# Three state columns decide which rows are drawn. Blank means "always". A row shows when
#   group in ("", p.Group) and sel_month in ("", p.Month) and method in ("", p.Method)      (this is the Phase 4 Show filter)
from hhs_groups import ALL_LABEL, GROUP_LABELS, KEY2LABEL, METHOD_LABELS, NO_COUNTY
GROUPS = [ALL_LABEL] + GROUP_LABELS
STATE_COLS = ["group", "sel_month", "method", "sel_county"]
gt = S2["hhs_group_trend_stage2"].assign(month=lambda d: pd.to_datetime(d["month"]))
mo = S2["hhs_monthly_stage2"].assign(month=lambda d: pd.to_datetime(d["month"])).sort_values("month").reset_index(drop=True)
fb = S2["hhs_flag_baseline_stage2"].assign(month=lambda d: pd.to_datetime(d["month"]), base_month=lambda d: pd.to_datetime(d["base_month"]))
fs = FS.assign(month=lambda d: pd.to_datetime(d["month"]))
months = list(mo["month"])
n = len(months)
assert n == 143 and set(gt["group"]) == set(GROUPS)
mlabel = {m: m.strftime("%b %Y") for m in months}
METHOD_COLS = {METHOD_LABELS[0]: "flag_mean_sd", METHOD_LABELS[1]: "flag_robust", METHOD_LABELS[2]: "flag_robust_min"}
METHOD_KEY = {METHOD_LABELS[0]: "mean_sd", METHOD_LABELS[1]: "median_mad", METHOD_LABELS[2]: "median_mad"}
EVID = [pd.Timestamp(f"2023-{mm}-01") for mm in (10, 11, 12)]        # the months the headline is about: always selectable
FBD = {k: v.sort_values("k") for k, v in fb.groupby(["group", "month"])}
FSD = {k: v.set_index("method") for k, v in fs.groupby(["group", "month"])}

TX0, TX1 = SIDE + TEACH_PAD + 36, W - SIDE - TEACH_PAD - 8
PLOT_Y0, PLOT_Y1 = TREND_Y0 + 56, TREND_Y0 + TREND_H - 36
assert PLOT_Y1 - PLOT_Y0 == 122 and TX1 > TX0
X = lambda i: TX0 + i / (n - 1) * (TX1 - TX0)
DOT_DX = (COL_W - 64) / 11
PY0, PY1 = TY_P0 + 14, TY_P0 + PANEL_H - 14          # the value range inside a teaching panel
LINE_HALF = 1.125                                     # trend line is 2.25 px wide


def nice_axis(vmin, vmax):
    raw = (vmax - vmin) / 3
    mag = 10 ** np.floor(np.log10(raw))
    step = next(m * mag for m in (1, 2, 5, 10) if m * mag >= raw)
    return np.floor(vmin / step) * step, np.ceil(vmax / step) * step, step


def ribbon_poly(xs, ys, half):
    """A polyline as ONE polygon: offset every vertex along its averaged normal, left side forward, right side back."""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    dx, dy = np.gradient(xs), np.gradient(ys)
    ln = np.hypot(dx, dy)
    assert (ln > 0).all()
    nx, ny = -dy / ln, dx / ln
    px = np.concatenate([xs + nx * half, (xs - nx * half)[::-1]])
    py = np.concatenate([ys + ny * half, (ys - ny * half)[::-1]])
    return list(px), list(py)


first_inc = int(mo.index[mo["hhs_incomplete"]].min())
assert mo.loc[first_inc:, "hhs_incomplete"].all(), "the incomplete months must be one block at the end"
cv.rect("inc_band", X(first_inc), PLOT_Y0, TX1 + 6, PLOT_Y1, "inc", color=HEX["inc"])

SELECTABLE = {}
for g in GROUPS:
    s = gt[gt["group"] == g].sort_values("month").reset_index(drop=True)
    assert len(s) == n and list(s["month"]) == months
    cas = s["caseload"].to_numpy()
    lo, hi, step = nice_axis(cas.min(), cas.max())
    ticks = np.arange(lo, hi + step / 2, step)
    assert 2 <= len(ticks) <= 8 and lo <= cas.min() and hi >= cas.max()
    Yv = lambda v, lo=lo, hi=hi: PLOT_Y1 - (v - lo) / (hi - lo) * (PLOT_Y1 - PLOT_Y0)
    for j, t in enumerate(ticks):
        cv.rect(f"grid|{g}|{j}", TX0, Yv(t) - .5, TX1, Yv(t) + .5, "hair", color=HEX["hair"], group=g)
    xs, ys = [X(i) for i in range(n)], Yv(cas)
    cv.line(f"area|{g}", xs + [xs[-1], xs[0]], list(ys) + [PLOT_Y1, PLOT_Y1], "tint", color=HEX["tint"], group=g)      # FLAT tint
    rx, ry = ribbon_poly(xs, ys, LINE_HALF)
    cv.line(f"line|{g}", rx, ry, "line", color=HEX["line"], group=g)
    for lab, col in METHOD_COLS.items():                                  # flag markers: one set per method
        for i in s.index[s[col]]:
            cv.disc(f"marker|{g}|{lab}|{i}", xs[i], ys[i], 3.6, "flag", n=10, color=HEX["flag"], group=g, method=lab, click=mlabel[months[i]], mode="month")
    flagged = set(s.loc[s["flag_mean_sd"] | s["flag_robust"] | s["flag_robust_min"], "month"])
    SELECTABLE[g] = sorted(flagged | set(EVID))
    for m in SELECTABLE[g]:                                               # selected-month ring and guide
        i, ml_ = months.index(m), mlabel[m]
        tag = dict(group=g, sel_month=ml_)
        cv.rect(f"selguide|{g}|{ml_}", xs[i] - .5, PLOT_Y0, xs[i] + .5, PLOT_Y1, "dim", color=HEX["dim"], **tag)
        cv.disc(f"selglow|{g}|{ml_}", xs[i], ys[i], 11, "glow", n=16, color=HEX["glow"], **tag)
        cv.disc(f"selring|{g}|{ml_}", xs[i], ys[i], 7.5, "ink_ring", n=16, color=HEX["ink_ring"], **tag)
        cv.disc(f"seldot|{g}|{ml_}", xs[i], ys[i], 5.5, "flag", n=16, color=HEX["flag"], **tag)

    # the four teaching panels, one state per (group, month); dots are method-free, centre/band/month dot carry the method
    for m in SELECTABLE[g]:
        ml_ = mlabel[m]
        dots, det = FBD[(g, m)], FSD[(g, m)]
        assert len(dots) == 12 and len(det) == 2, f"panel data missing for {g} {ml_}"
        month_pct = float(det.loc["mean_sd", "month_pct"])
        vals = list(dots["base_pct"]) + [month_pct]
        pad = (max(vals) - min(vals)) * 0.08 or 0.5
        lo_s, hi_s = min(vals) - pad, max(vals) + pad
        yv = lambda v, lo_s=lo_s, hi_s=hi_s: PY1 - (v - lo_s) / (hi_s - lo_s) * (PY1 - PY0)
        clip = lambda y: min(max(y, PY0), PY1)
        for pn in range(4):
            x0 = tx0 + TEACH_PAD + pn * (COL_W + COL_GAP)
            for r in dots.itertuples():
                cv.disc(f"pdot|{g}|{ml_}|{pn}|{r.k}", x0 + 16 + (r.k - 1) * DOT_DX, yv(r.base_pct), 4, "dot", n=12, color=HEX["dot"], group=g, sel_month=ml_)
            for lab in METHOD_LABELS:
                d = det.loc[METHOD_KEY[lab]]
                flag = bool(d["flag"]) if lab != METHOD_LABELS[2] else bool(d["flag_larger"])
                tag = dict(group=g, sel_month=ml_, method=lab)
                mx, my = x0 + COL_W - 20, yv(month_pct)
                if pn >= 2:                                               # step 3: the normal range
                    yt, yb = clip(yv(d["hi"])), clip(yv(d["lo"]))
                    if yb - yt < 2:
                        yt, yb = clip(yv(d["center"]) - 1), clip(yv(d["center"]) + 1)
                    cv.rect(f"pband|{g}|{ml_}|{lab}|{pn}", x0 + 6, yt, x0 + COL_W - 6, yb, "band_tint", color=HEX["band_tint"], **tag)
                if pn >= 1:                                               # step 2 on: the centre line
                    yc = clip(yv(d["center"]))
                    cv.rect(f"pctr|{g}|{ml_}|{lab}|{pn}", x0 + 6, yc - 1, x0 + COL_W - 6, yc + 1, "band", color=HEX["band"], **tag)
                if pn == 3:                                               # step 4: the gap, dashed
                    ya, yb2 = sorted((clip(yv(d["center"])), clip(my)))
                    for k in range(int((yb2 - ya) // 7) + 1):
                        y1 = ya + 7 * k
                        if y1 + 3 <= yb2 + 1e-9:
                            cv.rect(f"pgap|{g}|{ml_}|{lab}|{pn}|{k}", mx - .75, y1, mx + .75, y1 + 3, "flag", color=HEX["flag"], **tag)
                if flag:
                    cv.disc(f"pmglow|{g}|{ml_}|{lab}|{pn}", mx, my, 10, "glow", n=14, color=HEX["glow"], **tag)
                cv.disc(f"pmonth|{g}|{ml_}|{lab}|{pn}", mx, my, 5.5, "flag" if flag else "ink_ring", n=14,
                        color=HEX["flag" if flag else "ink_ring"], **tag)


flush()
# 3c  PHASE 2 (part B): who moved, the map, the legend, the selected-county outline. SHAPES ONLY (text is Phase 3).
# Who-moved rows are in a FIXED order (All groups first), so the group names are static text for the background image.
mv = S2["hhs_group_moves_stage2"].assign(month=lambda d: pd.to_datetime(d["month"]))
mv["group"] = mv["group"].map(KEY2LABEL)
assert mv["group"].notna().all(), "a Stage 2 group key is missing from KEY2LABEL"
ml = pd.read_csv(OUT / "hhs_map_layer.csv")
assert set(ml["group"]) == set(GROUPS) and set(ml["step"]) == {f"Q{i}" for i in range(1, 6)}, "map layer must hold 7 groups and steps Q1..Q5"

ROW_PITCH, ROWS_Y0, ROW_HALF = 36, BOT_Y0 + 88, 17
ROW_X0, ROW_X1 = MOVES_BOX[0] + 12, MOVES_BOX[2] - 12
BAR_CX, BAR_HALF, BAR_T = 385, 95, 12
assert ROWS_Y0 + (len(GROUPS) - 1) * ROW_PITCH + ROW_HALF <= MOVES_BOX[3] - 40, "who-moved rows leave no room for the footer"
ROW_CY = {g: ROWS_Y0 + r * ROW_PITCH for r, g in enumerate(GROUPS)}
MOVE_MONTHS = sorted(set().union(*SELECTABLE.values()))
_mi = {m: i for i, m in enumerate(months)}


def nearest(g, m):
    """The month to show when group g is clicked while month m is picked: g's nearest selectable month (a tie goes to the later one)."""
    return min(SELECTABLE[g], key=lambda c: (abs(_mi[c] - _mi[m]), -_mi[c]))


for m in MOVE_MONTHS:                                                 # full-width click area for every row, picked row tinted
    for g in GROUPS:
        box = (ROW_X0, ROW_CY[g] - ROW_HALF, ROW_X1, ROW_CY[g] + ROW_HALF)
        ck = dict(click=g, click2=mlabel[nearest(g, m)], mode="group")
        cv.round_rect(f"hit|{mlabel[m]}|{g}", *box, 10, "hit", n=6, color=HEX["hit"], sel_month=mlabel[m], **ck)
        cv.round_rect(f"rowsel|{mlabel[m]}|{g}", *box, 10, "sel_fill", n=6, color=HEX["sel_fill"], group=g, sel_month=mlabel[m], **ck)
cv.rect("moves_axis", BAR_CX - .5, ROWS_Y0 - ROW_HALF - 4, BAR_CX + .5, ROW_CY[GROUPS[-1]] + ROW_HALF + 4, "dim", color=HEX["dim"])
all_mom = gt[gt["group"] == ALL_LABEL].set_index("month")["mom_pct"]
MOVE_MONTHS = sorted(set().union(*SELECTABLE.values()))
for m in MOVE_MONTHS:
    ml_ = mlabel[m]
    d = mv[mv["month"] == m].set_index("group")["pct_change"]
    assert len(d) == len(GROUP_LABELS) and d.notna().all() and pd.notna(all_mom[m]), f"who-moved data missing for {ml_}"
    vals = {ALL_LABEL: float(all_mom[m]) * 100, **{g: float(d[g]) for g in GROUP_LABELS}}      # moves file is in percent, trend file in a fraction
    chk = gt[(gt["month"] == m) & (gt["group"] != ALL_LABEL)].set_index("group")["mom_pct"] * 100
    assert all(abs(chk[g] - d[g]) < 1e-6 for g in GROUP_LABELS), f"mom_pct and pct_change disagree for {ml_}"
    top = max(abs(v) for v in vals.values()) or 1.0                   # bars scale to the largest move that month
    for g in GROUPS:
        v = vals[g]
        w = max(abs(v) / top * BAR_HALF, 1.5)
        x0, x1 = (BAR_CX - w, BAR_CX) if v < 0 else (BAR_CX, BAR_CX + w)
        lay = "flag" if v < 0 else "up"
        cv.rect(f"mbar|{ml_}|{g}", x0, ROW_CY[g] - BAR_T / 2, x1, ROW_CY[g] + BAR_T / 2, lay, color=HEX[lay], sel_month=ml_, click=g, click2=mlabel[nearest(g, m)], mode="group")
for m in EVID:
    assert float(all_mom[m]) < 0, "the headline months must all be drops"

# the county map, placed inside the map card; the legend sits to its right
MAP_DX = MAP_BOX[0] + 24 - ml["x_px"].min()
MAP_DY = BOT_Y0 + 64 - ml["y_px"].min()
LEG_X0, LEG_W, LEG_PITCH, LEG_Y0 = 1084, 22, 28, BOT_Y0 + 70
assert ml["x_px"].max() + MAP_DX + 24 <= LEG_X0 and ml["y_px"].max() + MAP_DY <= MAP_BOX[3] - 16, "map does not fit its card"
assert LEG_X0 + LEG_W + 56 <= MAP_BOX[2]
for g in GROUPS:
    for pid, q in ml[ml["group"] == g].groupby("poly_id", sort=False):
        q = q.sort_values("point_order")
        assert q["step"].nunique() == 1 and q["county"].nunique() == 1
        k = q["step"].iloc[0].lower()
        cv.line(f"county|{g}|{pid}", list(q["x_px"] + MAP_DX), list(q["y_px"] + MAP_DY), k, color=HEX[k], group=g, mode="county", click=q["county"].iloc[0])
for s in range(5):                                                    # legend swatches, Q5 on top; the same five for every group
    y0 = LEG_Y0 + (4 - s) * LEG_PITCH
    cv.round_rect(f"legend|q{s + 1}", LEG_X0, y0, LEG_X0 + LEG_W, y0 + LEG_PITCH - 4, 4, f"q{s + 1}", n=4, color=HEX[f"q{s + 1}"])

# selected-county outline: every county ring once, as short quads (no self-touching ribbon), tagged with the county name in sel_county
SEL_HALF = 1.1
for pid, q in ml[ml["group"] == ALL_LABEL].groupby("poly_id", sort=False):
    q = q.sort_values("point_order")
    pts = [(float(a) + MAP_DX, float(b) + MAP_DY) for a, b in zip(q["x_px"], q["y_px"])]
    pts = [pt for i, pt in enumerate(pts) if i == 0 or pt != pts[i - 1]]
    if pts[0] != pts[-1]:
        pts.append(pts[0])
    cname = q["county"].iloc[0]
    for j in range(len(pts) - 1):
        (ax, ay), (bx, by) = pts[j], pts[j + 1]
        ln = float(np.hypot(bx - ax, by - ay))
        if ln < 1e-9:
            continue
        nx, ny = -(by - ay) / ln * SEL_HALF, (bx - ax) / ln * SEL_HALF
        cv.line(f"csel|{pid}|{j}", [ax + nx, bx + nx, bx - nx, ax - nx], [ay + ny, by + ny, by - ny, ay - ny], "ink_ring", color=HEX["ink_ring"], sel_county=cname)


flush()
# 3d  PHASE 3 (part A): map text and the county card (replaces the county tooltip and the old detail column).
# Pattern from wk49: frame, title, close X and content are polygons shown only while a county is picked. sel_county="*" means
# "any county picked", so the frame, X and static labels are drawn once; name and caseload are per county, the share is per group and county.
def txc(font, key, s_, x, base, px, layer, tracking=0.0, align="left", max_w=None, **cols):
    if max_w is not None:
        assert F[font].width(s_, px, tracking) <= max_w, f"text too wide ({F[font].width(s_, px, tracking):.0f} > {max_w}): {s_}"
    cv.glyph_rows(F[font], key, s_, x, base, px, layer, tracking=tracking, align=align, color=HEX[layer], **cols)


co = pd.read_csv(OUT / "hhs_county_stage2.csv")
sh = ml.drop_duplicates(["group", "county_code"])
state_share = {lab: float((co["share_" + key] * co["medicaid_caseload"]).sum() / co["medicaid_caseload"].sum() * 100) for key, lab in KEY2LABEL.items()}
SW_CY = {s_: LEG_Y0 + (4 - s_) * LEG_PITCH + (LEG_PITCH - 4) / 2 for s_ in range(5)}
for g in GROUPS:                                                      # map title, legend end labels and the state line: per group
    title = "County share of statewide caseload, SFY 2025" if g == ALL_LABEL else f"County share of {g}, SFY 2025"
    txc("h3", f"maptitle|{g}", title, MAP_BOX[0] + 24, BOT_Y0 + 34, 15, "ink", max_w=MAP_BOX[2] - MAP_BOX[0] - 48, group=g)
    v = sh[sh["group"] == g]
    lx = LEG_X0 + LEG_W + 8
    txc("body", f"legend|{g}|max", f"{v['share'].max():.1f}%", lx, base_for(SW_CY[4], 11), 11, "muted", group=g)
    txc("body", f"legend|{g}|min", f"{v['share'].min():.1f}%", lx, base_for(SW_CY[0], 11), 11, "muted", group=g)
    cap = "Share of statewide caseload" if g == ALL_LABEL else f"State: {state_share[g]:.1f}%"
    txc("body", f"legend|{g}|cap", cap, LEG_X0, LEG_Y0 + 5 * LEG_PITCH + 14, 11, "muted", max_w=MAP_BOX[2] - 16 - LEG_X0, group=g)

CARD_X0, CARD_X1 = LEG_X0, MAP_BOX[2] - 16
CARD_Y0, CARD_Y1 = LEG_Y0 + 5 * LEG_PITCH + 30, MAP_BOX[3] - 16
CARD_PAD = 14
CARD_IN = CARD_X1 - CARD_X0 - 2 * CARD_PAD
assert CARD_Y1 - CARD_Y0 >= 124, "county card too short"
STAR = dict(sel_county="*")
cv.round_rect("ccard|frame", CARD_X0, CARD_Y0, CARD_X1, CARD_Y1, 14, "panel", n=6, color=HEX["panel"], **STAR)
XB = 22                                                               # close button, top right of the card
xb0, yb0 = CARD_X1 - 10 - XB, CARD_Y0 + 10
cv.round_rect("ccard|close", xb0, yb0, xb0 + XB, yb0 + XB, 11, "chip_plain", n=5, color=HEX["chip_plain"], click=NO_COUNTY, mode="county", **STAR)
txc("h2", "ccard|x", "\u00d7", xb0 + XB / 2, base_for(yb0 + XB / 2, 14), 14, "muted", align="center", click=NO_COUNTY, mode="county", **STAR)
txc("body", "ccard|lbl_cap", "monthly caseload", CARD_X0 + CARD_PAD, CARD_Y0 + 124, 10.5, "muted", max_w=CARD_IN, **STAR)
caseload = co.set_index("county_code")["medicaid_caseload"]
for r in sh[sh["group"] == ALL_LABEL].itertuples():                   # per county: the name and the caseload
    nm = r.county
    txc("h2", f"ccard|name|{r.county_code}", nm, CARD_X0 + CARD_PAD, CARD_Y0 + 30, 14, "ink", max_w=CARD_IN - XB - 8, sel_county=nm)
    num = f"{int(round(caseload[r.county_code])):,}"
    txc("body_b", f"ccard|cas|{r.county_code}", num, CARD_X0 + CARD_PAD, CARD_Y0 + 108, 12, "ink", max_w=CARD_IN, sel_county=nm)
for r in sh.itertuples():                                             # per group and county: the share and what it is a share of
    nm = r.county
    txc("h2", f"ccard|share|{r.group}|{r.county_code}", f"{r.share:.1f}%", CARD_X0 + CARD_PAD, CARD_Y0 + 66, 28, "ink", -0.6,
        max_w=CARD_IN, group=r.group, sel_county=nm)
for g in GROUPS:
    what = "of statewide caseload" if g == ALL_LABEL else g
    txc("body", f"ccard|what|{g}", what, CARD_X0 + CARD_PAD, CARD_Y0 + 86, 11, "muted", max_w=CARD_IN, group=g, **STAR)


flush()
# 3e  PHASE 3 (part B): the two score tiles follow the picked group and month; the trend readout; axis labels.
# Tiles always show both plain methods (mean and SD, median and MAD), whatever method is picked. The label depends on the month only,
# the value and chip on group and month. A flagged tile adds a tinted background, a red value and a red chip.
TILES = [("tile1", TILE1, "mean_sd", "mean and SD"), ("tile2", TILE2, "median_mad", "median and MAD")]
CHIP_TXT = {False: "Score inside \u00b13: no flag.", True: "Score past \u00b13: flagged."}
for m in MOVE_MONTHS:
    ml_ = mlabel[m]
    for key, box, meth, nm in TILES:
        txc("body", f"{key}|label|{ml_}", f"{ml_}, {nm}", box[0] + 18, box[1] + 28, 12, "muted", max_w=TILE_W - 36, sel_month=ml_)
for g in GROUPS:
    for m in SELECTABLE[g]:
        ml_, det = mlabel[m], FSD[(g, m)]
        for key, box, meth, nm in TILES:
            sc, fl = float(det.loc[meth, "score"]), bool(det.loc[meth, "flag"])
            assert (abs(sc) > 3) == fl, f"{g} {ml_} {meth}: score {sc:.2f} and flag {fl} disagree with the 3-point rule"
            tag = dict(group=g, sel_month=ml_)
            x0, y0 = box[0], box[1]
            ink = "flag" if fl else "ink"
            if fl:
                cv.round_rect(f"{key}|tint|{g}|{ml_}", *box, 20, "tile_flag", n=6, color=HEX["tile_flag"], **tag)
            txc("h2", f"{key}|value|{g}|{ml_}", fmt(sc), x0 + 18, y0 + 73, 44, ink, -1.0, max_w=TILE_W - 36, **tag)
            cw = F["body_b"].width(CHIP_TXT[fl], 11) + 18
            assert cw <= TILE_W - 36, f"chip too wide: {CHIP_TXT[fl]}"
            lay = "chip_flag" if fl else "chip_plain"
            cv.round_rect(f"{key}|chip|{g}|{ml_}", x0 + 18, y0 + 88, x0 + 18 + cw, y0 + 109, 10.5, lay, n=4, color=HEX[lay], **tag)
            txc("body_b", f"{key}|chiptxt|{g}|{ml_}", CHIP_TXT[fl], x0 + 27, base_for(y0 + 98.5, 11), 11, ink, **tag)

# trend readout (replaces the trend tooltip): the picked month and its caseload, top left of the trend card
for g in GROUPS:
    sg = gt[gt["group"] == g].set_index("month")
    for m in SELECTABLE[g]:
        ml_ = mlabel[m]
        head = ml_
        rest = f"  {int(sg.loc[m, 'caseload']):,} people, {fmt_pct_(float(sg.loc[m, 'mom_pct']))} on the month"
        txc("h2", f"readout|a|{g}|{ml_}", head, TREND_BOX[0] + 24, TREND_Y0 + 34, 15, "ink", group=g, sel_month=ml_)
        wa = F["h2"].width(head, 15)
        txc("body", f"readout|b|{g}|{ml_}", rest, TREND_BOX[0] + 24 + wa, TREND_Y0 + 34, 13, "muted", max_w=600, group=g, sel_month=ml_)
# y-axis labels per group (the scale differs by group) and the year labels (same for every group)
for g in GROUPS:
    cas = gt[gt["group"] == g]["caseload"].to_numpy()
    lo, hi, step = nice_axis(cas.min(), cas.max())
    for j, t in enumerate(np.arange(lo, hi + step / 2, step)):
        lab = f"{round(t / 1e6, 3):g}M" if hi >= 1e6 else f"{round(t / 1e3, 3):g}K"
        yv_ = PLOT_Y1 - (t - lo) / (hi - lo) * (PLOT_Y1 - PLOT_Y0)
        txc("body", f"ytick|{g}|{j}", lab, TX0 - 10, base_for(yv_, 11), 11, "muted", align="right", group=g)
for yr in range(2015, 2026, 2):
    i = months.index(pd.Timestamp(f"{yr}-01-01"))
    txc("body", f"xtick|{yr}", str(yr), X(i), PLOT_Y1 + 22, 11, "muted", align="center")


flush()
# 3f  PHASE 3 (part C): who-moved text. Group names, column heads and footer are static; the heading, the statewide line and the
# percent, people and share columns change with the picked month (the tooltip of v1 becomes visible columns).
PCT_R, PPL_R, SHR_R = 548, 618, 668
mx_ = MOVES_BOX[0] + 24
colhead_base = ROWS_Y0 - ROW_HALF - 10
for key, lab, xr in (("pct", "change", PCT_R), ("ppl", "people", PPL_R), ("shr", "of move", SHR_R)):
    txc("body", f"mv|head|{key}", lab, xr, colhead_base, 11, "muted", align="right")
txc("body", "mv|footer", "Bars scale to the largest move that month. This shows who moved, not why.", mx_, MOVES_BOX[3] - 22, 11, "muted",
    max_w=MOVES_BOX[2] - MOVES_BOX[0] - 48)
all_s = gt[gt["group"] == ALL_LABEL].sort_values("month").set_index("month")
state_flag = (all_s["flag_mean_sd"] | all_s["flag_robust"])
state_change = all_s["caseload"].diff()
neg = lambda t: t.replace("-", MINUS)
for m in MOVE_MONTHS:
    ml_ = mlabel[m]
    tag = dict(sel_month=ml_)
    txc("h2", f"mv|title|{ml_}", f"{ml_}: who moved", mx_, BOT_Y0 + 34, 15, "ink", **tag)
    txc("body", f"mv|sub|{ml_}", neg(f"Statewide change, all groups: {state_change[m]:+,.0f} people"), mx_, BOT_Y0 + 56, 12, "muted", **tag)
    d = mv[mv["month"] == m].set_index("group")
    for g in GROUPS:
        if g == ALL_LABEL:
            pct, ppl, share = float(all_mom[m]) * 100, float(state_change[m]), None
        else:
            pct, ppl, share = float(d.loc[g, "pct_change"]), float(d.loc[g, "change_people"]), d.loc[g, "share_of_move"]
        shr = f"{int(round(share))}%" if (bool(state_flag[m]) and share is not None and pd.notna(share)) else "-"
        ck = dict(click=g, click2=mlabel[nearest(g, m)], mode="group")
        txc("body_b", f"mv|name|{ml_}|{g}", g, mx_, base_for(ROW_CY[g], 13), 13, "ink", max_w=BAR_CX - BAR_HALF - 12 - mx_, **tag, **ck)
        txc("body_b", f"mv|pct|{ml_}|{g}", neg(f"{pct:+.1f}%"), PCT_R, base_for(ROW_CY[g], 13), 13, "ink", align="right", **tag, **ck)
        txc("body", f"mv|ppl|{ml_}|{g}", neg(f"{ppl:+,.0f}"), PPL_R, base_for(ROW_CY[g], 13), 13, "muted", align="right", **tag, **ck)
        txc("body", f"mv|shr|{ml_}|{g}", shr, SHR_R, base_for(ROW_CY[g], 13), 13, "muted", align="right", **tag, **ck)


flush()
# 3g  PHASE 3 (part D): teaching-box text and the per-group header.
F["body1"] = TitleFont(FONT_DIR / FONT_FILES["body"], steps=1)     # steps=1 (one segment per curve) for the small captions: far fewer rows
fmt_z = lambda z: f"{z:.2f}".replace("-", MINUS)
THRESH = 3
CAP_X = [tx0 + TEACH_PAD + i * (COL_W + COL_GAP) for i in range(4)]
CAP_B = [ty0 + CAP_DY + 3 + 18 * k for k in range(3)]
txc("body", "teach|hint", "Click a flagged month on the trend to see how it was flagged.", tx0 + TEACH_PAD, ty0 + 66, 11, "muted", max_w=seg_x0 - 24 - tx0 - TEACH_PAD)
txc("body1", "teach|cap1a", "The 12 months before it,", CAP_X[0], CAP_B[0], 12, "muted")
txc("body1", "teach|cap1b", "oldest on the left.", CAP_X[0], CAP_B[1], 12, "muted")
for m in MOVE_MONTHS:                                              # title: the month only (the method is the segmented control)
    ml_ = mlabel[m]
    txc("h2", f"teach|title|{ml_}", f"How the flag works \u00b7 {ml_}", tx0 + TEACH_PAD, ty0 + 46, 17, "ink", sel_month=ml_, max_w=seg_x0 - 24 - tx0 - TEACH_PAD)
neg2 = lambda t: t.replace("-", MINUS)
for g in GROUPS:
    for m in SELECTABLE[g]:
        ml_, det = mlabel[m], FSD[(g, m)]
        flush()
        month_pct = float(det.loc["mean_sd", "month_pct"])
        for lab in METHOD_LABELS:
            d = det.loc[METHOD_KEY[lab]]
            flag = bool(d["flag"]) if lab != METHOD_LABELS[2] else bool(d["flag_larger"])
            mean_m = lab == METHOD_LABELS[0]
            tag = dict(group=g, sel_month=ml_, method=lab)
            if lab == METHOD_LABELS[2]:
                if flag:
                    verdict = f"Past \u00b13 and gap of {d['min_move']:.2f}+ pts: flagged."
                elif abs(d["score"]) > THRESH:
                    verdict = f"Past \u00b13 but gap under {d['min_move']:.2f} pts: no flag."
                else:
                    verdict = "Inside \u00b13: not flagged."
            else:
                verdict = "Past \u00b13: flagged." if flag else "Inside \u00b13: not flagged."
            caps = [(CAP_X[1], ["Typical change: the mean." if mean_m else "Typical change: the median.", neg2(f"{d['center']:+.2f}% a month")]),
                    (CAP_X[2], ["Usual wobble: std deviation." if mean_m else "Usual wobble: 1.4826 \u00d7 MAD.",
                                neg2(f"Spread {d['spread']:.2f} pts. Band {d['lo']:+.1f}% to {d['hi']:+.1f}%.")]),
                    (CAP_X[3], [f"Score = gap \u00f7 spread = {fmt_z(d['score'])}", verdict,
                                neg2(f"This month {month_pct:+.2f}%. Gap {month_pct - d['center']:+.2f} pts.")])]
            sd_over_mad = float(det.loc["mean_sd", "spread"] / det.loc["median_mad", "spread"])
            if mean_m and sd_over_mad >= 5:
                caps[1][1].append(f"Extreme months inflate it: {sd_over_mad:.0f}\u00d7 the MAD.")
            for ci, (x, lines) in enumerate(caps):
                for li, t in enumerate(lines):
                    txc("body1", f"teach|cap|{g}|{ml_}|{lab}|{ci}|{li}", t, x, CAP_B[li], 12, "muted" if li == 0 else "ink", max_w=COL_W, **tag)

# per-group header: kicker, headline (two tones, wrapped to two lines), subtitle; the claim is checked, then the text is built from the check
claim = {}
for g in GROUPS:
    sg = gt[gt["group"] == g].set_index("month").loc[EVID]
    holds = (not sg["flag_mean_sd"].any()) and bool(sg["flag_robust"].all()) and bool((sg["mom_pct"] < 0).all())
    claim[g] = (holds, int(sg["flag_mean_sd"].sum()), int(sg["flag_robust"].sum()), sg["mom_pct"].abs().min() * 100, sg["mom_pct"].abs().max() * 100)
assert claim[ALL_LABEL][0], "the statewide headline claim no longer holds; rewrite the headline"
HEAD_W = 765      # tiles start at x 804; the longest first sentence is asserted against this
for g in GROUPS:
    holds, a, b, lo_pct, hi_pct = claim[g]
    sgm = gt[gt["group"] == g]
    scope = "all groups" if g == ALL_LABEL else g.lower()
    txc("body_b", f"kick|{g}", f"Anomaly detection \u00b7 Texas Medicaid and CHIP \u00b7 {scope}".upper(), SIDE + 20, BAR_Y0 + BAR_H / 2 + 4, 11, "muted",
        tracking=1.2, max_w=700, group=g)
txc("body", "sub|static", "Pick a group. Pick a method. Click a flagged month.", SIDE, HERO_Y0 + 132, 13, "muted", sel_county="-")   # "-": only while no county is picked


# 3h  PHASE 3 (part E): the headline and the line under it follow EVERY click.
#   headline  = picked month and method vs the other method, for the picked group (group, month, method)
#   subtitle  = what the picked group did that month (group, month)
#   county line (replaces the "Pick a group..." hint while a county is picked) = that county's share vs the state's (group, county)
flush()
F["body1b"] = TitleFont(FONT_DIR / FONT_FILES["body_b"], steps=1)


def head_rows(key, s1, s2, **tags):
    lines = [[(w, "ink") for w in s1.split()], [(w, "muted") for w in s2.split()]]    # one sentence per line: no orphan words
    for ln in lines:
        assert F["head"].width(" ".join(w for w, _ in ln), HEAD_PX, HEAD_TRACK) <= HEAD_W, f"headline line too wide for {key}: {' '.join(w for w, _ in ln)}"
    for li, ln in enumerate(lines):
        x, runs = SIDE, []
        for w, tone in ln:
            if runs and runs[-1][1] == tone:
                runs[-1][0].append(w)
            else:
                runs.append(([w], tone))
        for ri, (ws, tone) in enumerate(runs):
            t = " ".join(ws) + (" " if ri < len(runs) - 1 else "")
            txc("head", f"{key}|{li}|{ri}", t, x, HEAD_BASE1 + li * HEAD_LEAD, HEAD_PX, tone, HEAD_TRACK, **tags)
            x += F["head"].width(t, HEAD_PX, HEAD_TRACK)


NAME = {METHOD_LABELS[0]: "Mean and SD", METHOD_LABELS[1]: "Median and MAD", METHOD_LABELS[2]: "Larger moves"}
for g in GROUPS:
    sg = gt[gt["group"] == g].sort_values("month").set_index("month")
    diff = sg["caseload"].diff()
    for m in SELECTABLE[g]:
        flush()
        ml_, det = mlabel[m], FSD[(g, m)]
        flags = {METHOD_LABELS[0]: bool(det.loc["mean_sd", "flag"]), METHOD_LABELS[1]: bool(det.loc["median_mad", "flag"]),
                 METHOD_LABELS[2]: bool(det.loc["median_mad", "flag_larger"])}
        for lab in METHOD_LABELS:
            other = METHOD_LABELS[1] if lab == METHOD_LABELS[0] else METHOD_LABELS[0]
            word = lambda f: "caught it" if f else "missed it"
            s1 = f"{ml_}: {NAME[lab]} {word(flags[lab])}."
            s2 = f"{NAME[other]} did too." if flags[other] == flags[lab] else f"{NAME[other]} {word(flags[other])}."
            head_rows(f"head|{g}|{ml_}|{lab}", s1, s2, group=g, sel_month=ml_, method=lab)
        pct, ppl = float(sg.loc[m, "mom_pct"]) * 100, float(diff[m])
        who = "Statewide caseload" if g == ALL_LABEL else g
        sub_ = neg2(f"{who} {'fell' if pct < 0 else 'rose'} {abs(pct):.1f}% in {ml_}: {abs(ppl):,.0f} {'fewer' if ppl < 0 else 'more'} people.")
        txc("body", f"sub|{g}|{ml_}", sub_, SIDE, HERO_Y0 + 112, 13, "muted", max_w=TILE1[0] - SIDE - 24, group=g, sel_month=ml_)

# the county line: name | share | "of <group>" | above/below | "the state's X%". Positions come from measured widths, so the gaps stay even.
#   share is right-aligned; the shared "of <group>" text follows it; the comparison word is right-aligned against the shared state text.
flush()
CL_B = HERO_Y0 + 132
GAP_C = 12
FB, FM = F["body1b"], F["body1"]
names_w = max(FB.width(f"{r.county} County", 13) for r in sh[sh["group"] == ALL_LABEL].itertuples())
share_w = max(FB.width(f"{r.share:.1f}%", 13) for r in sh.itertuples())
cmp_w = max(FM.width(w_, 13) for w_ in ("above", "below", "near"))
C2R = SIDE + names_w + GAP_C + share_w                      # right edge of the share column
C3 = C2R + GAP_C                                            # shared "of <group>" starts here
for r in sh[sh["group"] == ALL_LABEL].itertuples():
    txc("body1b", f"cline|name|{r.county_code}", f"{r.county} County", SIDE, CL_B, 13, "ink", sel_county=r.county)
LINE_MAX = 790                                              # the score tiles start at x 804
for g in GROUPS:
    what = "of statewide caseload" if g == ALL_LABEL else f"of {g.lower()}"
    txc("body1", f"cline|what|{g}", what, C3, CL_B, 13, "muted", group=g, sel_county="*")
    end_ = C3 + FM.width(what, 13)
    if g != ALL_LABEL:
        cx = end_ + GAP_C + cmp_w                            # right edge of the comparison word
        st_txt = f"the state's {state_share[g]:.1f}%"
        assert cx + 6 + FM.width(st_txt, 13) <= LINE_MAX, f"county line for {g} runs under the tiles"
        txc("body1", f"cline|state|{g}", st_txt, cx + 6, CL_B, 13, "muted", group=g, sel_county="*")
    else:
        assert end_ <= LINE_MAX
CMPX = {g: C3 + FM.width(f"of {g.lower()}", 13) + GAP_C + cmp_w for g in GROUPS if g != ALL_LABEL}
for r in sh.itertuples():
    txc("body1b", f"cline|share|{r.group}|{r.county_code}", f"{r.share:.1f}%", C2R, CL_B, 13, "ink", align="right", group=r.group, sel_county=r.county)
    if r.group != ALL_LABEL:
        st = state_share[r.group]
        cmpw = "above" if round(r.share, 1) > round(st, 1) else ("below" if round(r.share, 1) < round(st, 1) else "near")
        txc("body1", f"cline|cmp|{r.group}|{r.county_code}", cmpw, CMPX[r.group], CL_B, 13, "muted", align="right", group=r.group, sel_county=r.county)


# 3i  footer: two static note lines (Inter Medium 11), and the credit in the headline font, right-aligned on the second line
fi_ = pd.Timestamp(mo.loc[first_inc, "month"]).strftime("%b %Y")
FOOT1 = f"Trend axis does not start at zero. HHS marks {fi_} onward as incomplete. Source: HHSC Healthcare Statistics."
FOOT2 = "Independent analysis of public data, not an HHSC product."
CREDIT = "Created by Luis Pablo Martinez"
txc("body1", "foot|1", FOOT1, SIDE, NOTES_Y0 + 12, 11, "muted", max_w=W - 2 * SIDE)
txc("body1", "foot|2", FOOT2, SIDE, NOTES_Y0 + 29, 11, "muted", max_w=W - 2 * SIDE - 260)
txc("head", "foot|credit", CREDIT, W - SIDE, NOTES_Y0 + 29, 14, "ink", -0.3, align="right")

flush()
# 4  ASSERTS before the conversion
flush()
df = pd.concat(CHUNKS, ignore_index=True)
CHUNKS.clear()
for c in STATE_COLS + ["click2"]:
    df[c] = df[c].fillna("") if c in df else ""
assert not df.duplicated(["poly_id", "point_order"]).any(), "duplicate (poly_id, point_order)"
assert df[["layer", "poly_id", "point_order", "x_px", "y_px", "color", "mode", "view", "when", "place", "click"] + STATE_COLS].notna().all().all()
used, stacked = set(df.color), {h for _, h in STACK}
assert used <= stacked, f"drawn with no stack entry: {used - stacked}"
undrawn = [n for n, h in STACK if h not in used]                  # Phase 2 to 4 will draw these; the final build asserts none left
assert df.x_px.between(0, W).all() and df.y_px.between(0, H_PX).all()
sizes = df.groupby("poly_id").size()
assert (sizes >= 3).all(), "degenerate shape (under 3 points)"
assert (df.groupby("poly_id").point_order.apply(lambda s: list(s) == list(range(1, len(s) + 1)))).all(), "point_order must run 1..n"

# preview: look before Tableau
def show(frame, g, m, lab, c=""):
    """The rows Tableau draws for one state: the Phase 4 Show filter, written here so the preview and the cost check use it."""
    return frame[frame.group.isin(["", g]) & frame.sel_month.isin(["", m]) & frame.method.isin(["", lab]) & frame.sel_county.isin(["", c, "*"] if c else ["", "-"])]


def preview(path, g=ALL_LABEL, m="Oct 2023", lab=METHOD_LABELS[1], scale=2, county=""):
    """Pillow only (it is in requirements.txt). Painted at 2x, then shrunk, for smooth edges."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W * scale, H_PX * scale), "#" + HEX["ground"])
    draw = ImageDraw.Draw(img)
    # z_levels gives the BACK layer the HIGHEST z (z = len(stack) - i), so the preview paints z descending
    d = show(df, g, m, lab, county).assign(z=lambda t: t.color.map(Z_BY_COLOR)).sort_values(["z", "poly_id", "point_order"], ascending=[False, True, True], kind="stable")
    for (z, pid), g in d.groupby(["z", "poly_id"], sort=False):
        draw.polygon([(x * scale, y * scale) for x, y in zip(g.x_px, g.y_px)], fill="#" + g.color.iloc[0])
    img.resize((W, H_PX), Image.LANCZOS).save(path)


preview(CANVAS_OUT / "preview_base.png")
G2 = "Children's Medicaid"
preview(CANVAS_OUT / "preview_children.png", G2, mlabel[SELECTABLE[G2][0]], METHOD_LABELS[2], county="Travis")
if os.environ.get("HHS_HEADERS"):                              # contact sheet of every group's header (crop of the top 215 px), for a look before Tableau
    from PIL import Image
    tiles = []
    for gg in GROUPS:
        mm = mlabel[SELECTABLE[gg][0]]
        preview(CANVAS_OUT / "_tmp_prev.png", gg, mm, METHOD_LABELS[0], scale=1)
        tiles.append(Image.open(CANVAS_OUT / "_tmp_prev.png").crop((0, 0, W, 215)).copy())
    sheet = Image.new("RGB", (W, 215 * len(tiles)))
    for i, t in enumerate(tiles):
        sheet.paste(t, (0, 215 * i))
    sheet.save(CANVAS_OUT / "preview_headers.png")
    try:
        (CANVAS_OUT / "_tmp_prev.png").unlink()
    except OSError:
        pass                                                   # the cloud shell cannot delete; harmless

# COST CHECK: rows Tableau draws per view, over every state a click can reach (text adds to this in Phase 3)
cnt = df.groupby(STATE_COLS).size().reset_index(name="n")        # rows per state-tag combination; a state is a sum over the combinations it shows
per_view = []
for g in GROUPS:
    for m in SELECTABLE[g]:
        for lab in METHOD_LABELS:
            k = cnt[cnt.group.isin(["", g]) & cnt.sel_month.isin(["", mlabel[m]]) & cnt.method.isin(["", lab]) & (cnt.sel_county.isin(["", "-"]))]
            per_view.append(int(k["n"].sum()))
PER_VIEW_MAX = max(per_view)
assert PER_VIEW_MAX <= 70_000, f"a view draws {PER_VIEW_MAX:,} rows: too many (target about 56k with all text, see the plan)"


# 4b  PHASE 4 CHECKS: every click value is one the parameters accept, and every state a click can reach exists in the data
assert METHODS == METHOD_LABELS, "segment labels must equal the p.Method values"
assert set(df["mode"]) == {"main", "group", "month", "method", "county"}, f"unexpected modes: {set(df['mode'])}"
grp = df[df["mode"] == "group"]
assert set(grp["click"]) == set(GROUPS), "group clicks must be group labels"
for g, c2 in grp[["click", "click2"]].drop_duplicates().itertuples(index=False):
    assert c2 in {mlabel[m] for m in SELECTABLE[g]}, f"fallback month {c2} is not selectable for {g}"
assert set(df.loc[df["mode"] == "method", "click"]) == set(METHOD_LABELS)
assert set(df.loc[df["mode"] == "month", "click"]) <= {mlabel[m] for g in GROUPS for m in SELECTABLE[g]}
assert NO_COUNTY in set(df.loc[df["mode"] == "county", "click"]) and (df.loc[df["mode"] == "county", "click"] != "").all()
# a click on a group in any reachable (group, month) state lands on a (group, month) that has teaching panels, tiles and a readout
need = {(g, mlabel[m]) for g in GROUPS for m in SELECTABLE[g]}
for m in MOVE_MONTHS:
    for g in GROUPS:
        assert (g, mlabel[nearest(g, m)]) in need

# 5  CONVERT then WRITE
out = df.copy()
out["lon"] = (out["x_px"] - W / 2) / DEG_PX
out["lat"] = (H_PX / 2 - out["y_px"]) / DEG_PX
assert (out["lon"] * DEG_PX + W / 2 - out["x_px"]).abs().max() < 1e-9
assert (H_PX / 2 - out["lat"] * DEG_PX - out["y_px"]).abs().max() < 1e-9
assert out.lon.between(-(W / 2) / DEG_PX, (W / 2) / DEG_PX).all() and out.lat.between(-(H_PX / 2) / DEG_PX, (H_PX / 2) / DEG_PX).all()
COLUMNS = ["layer", "poly_id", "point_order", "lat", "lon", "color", "mode", "view", "when", "place", "click", "click2"] + STATE_COLS
out = out[COLUMNS].copy()
out["z"] = out["color"].map(Z_BY_COLOR)
assert out["z"].notna().all() and out["z"].between(1, len(STACK)).all()
CSV_PATH = CANVAS_OUT / "hhs_canvas_v2.csv"
tmp = CSV_PATH.with_suffix(".csv.tmp")                               # streamed: the whole file as one string would not fit in memory
out.to_csv(tmp, index=False, chunksize=200_000)
os.replace(tmp, CSV_PATH)
back = pd.read_csv(CSV_PATH, dtype={"color": str}, keep_default_na=False, nrows=20_000)
pd.testing.assert_frame_equal(back, out.head(20_000).reset_index(drop=True))
with open(CSV_PATH, "rb") as fh:
    n_lines = sum(1 for _ in fh) - 1
assert n_lines == len(out), f"csv has {n_lines:,} data lines, expected {len(out):,}"

# palette sorted by z ascending (same as wk50's untested experiment; wk49 sorted by hex) and the colour map, one entry per hex drawn.
# z is highest at the BACK, so ascending = front to back. In Tableau, Color sorted by Z Minimum ascending is what wk49 and wk50 used.
colors = sorted(set(out["color"]), key=lambda c: Z_BY_COLOR[c])
items = "\n".join(f"      <color>#{c}</color>" for c in colors)
tps = f"  <color-palette custom='true' name='HHSC' type='regular'>\n{items}\n  </color-palette>\n"
write_atomic(OUT / "hhs_palette.tps", tps)
maps = "\n".join(f"            <map to='#{c.lower()}'>\n              <bucket>&quot;{c}&quot;</bucket>\n            </map>" for c in colors)
write_atomic(OUT / "hhs_color_map.xml", maps)
assert tps.count("<color>") == len(colors) and maps.count("<map ") == len(colors)

print("click modes:", dict(df["mode"].value_counts()))
print(f"rows {len(out):,} | shapes {df.poly_id.nunique():,} | colours drawn {len(colors)} of {len(STACK)} | canvas {W} x {H_PX}")
print("rows per layer:", dict(df.groupby("layer").size().sort_values(ascending=False).head(8)))
print(f"per view (shapes only): median {int(np.median(per_view)):,}, max {PER_VIEW_MAX:,} over {len(per_view)} states | default view {len(show(df, ALL_LABEL, 'Oct 2023', METHOD_LABELS[1])):,}")
print("selectable months per group:", {g: len(v) for g, v in SELECTABLE.items()})
print("still to draw (Phase 3 and 4):", undrawn)
print("wrote", CSV_PATH, "and", CANVAS_OUT / "preview_base.png")
