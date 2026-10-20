"""
build_hhs_canvas.py   (Stage 3, FILL-IN TEMPLATE)
Geometry for the Tableau canvas. Reads the Stage 2 hand-off files, writes ONE long CSV
with a `layer` column. Tableau: MAKEPOINT(lat, lon) per layer, Path = point_order.

Same rules as explore_hhs_enrollment.py (Stage 2): ____ is a blank, answer the ASK YOURSELF first,
predict, run, let the assert judge you. Text alignment is computed here, never in Tableau.
Bars and areas are polygons (closed corner rows), never thick lines.

Map panel (step 8): real Texas county outlines from a Census boundary file, projected into this canvas.

DESIGN NOTE (reference: tidy-tuesday/2026-01-20, the APOD dashboard)
Reuse its structure, swap the skin.
  Structure to copy
    - kicker line (small caps, one line): what and where the data comes from
    - headline = ONE claim the data proves, guarded by an assert (like "7 in 10 appear once")
    - subtitle = the reading order of the panels, with arrows
    - four cards, each with a claim-style title + a one-line "how to read this"
    - footnote strip under a thin accent rule: caveats first, then source, then "Created by Luis Pablo Martinez"
    - hover on every mark; dot-matrix tiles for a share (lit dots out of 100)
  Four cards for this project
    1 statewide trend (+ preliminary band, flagged months)     2 risk-group mix
    3 county map, May 2026, share of county caseload           4 optional: 100-dot tile of the latest month's mix
    A fourth card means moving the panel constants (TX/MX/MAP) and adding one dot layer. Not needed to ship.
  Skin: Texas HHS colors instead of NASA blue/amber
    Sampled from rendered hhs.texas.gov screenshots, NOT from an HHSC brand guide. Confirm before relying on them.
      deep navy  #162e51   (site header; use for the canvas background)
      blue       #1a4480   (top bar; use for card fill or outlines)
      cyan       #28a0cb   (search button, active-nav underline; use for the highlight / accent rule)
      link blue  #0050d8   (links)
      white      #ffffff   (text)
    Keep contrast: white text on navy passes; cyan on navy is fine for marks, check it for small text.
    Pick ONE highlight color (cyan) and one warning color for flagged months, so the eye has one thing to find.
  Guardrails
    - Say "independent analysis of public HHSC data" in the footnote. Colors alone can read as an agency product.
    - Descriptive wording only: no "backlog", "failure", or cause claims. Cite the source for any labeled event.
    - Label preliminary months and the anomaly rule in the notes strip.

STAGE 3 NOTE: before/after anomaly view (Tableau Dynamic Zone Visibility)
  Idea: one trend panel, two views the reader toggles between.
    view 1 "Mean and SD"    : the score as first built (the baseline one crash can inflate)
    view 2 "Median and MAD" : the robust score + the minimum-move rule
  Story: one big drop inflates a mean/SD baseline for the next 12 months and hides what follows
    (Sep 2023 scored -3.0 under mean/SD, -39.8 under median/MAD). Median/MAD is not blinded.
  Honest framing: median/MAD also flags MORE months in quiet windows (the three small 2023 months).
    Show that, and show the minimum-move rule that handles it. Do not present only the flattering half.
  Data: keep ONE combined CSV (layer column). Add a `view` column: "std" | "robust" on the anomaly markers
    and on the annotation text rows; shared layers leave it blank. A month flagged in both views appears twice.
    Stage 2 must therefore export BOTH scores and BOTH flags (z_mean_sd, z_robust, flag_mean_sd, flag_robust),
    so the old z is renamed and kept, not deleted.
  Tableau: a STRING parameter "Anomaly view" with two values (integer/float parameters crash Tableau Public desktop).
    Boolean calcs: [Show std] = [Anomaly view] = "Mean and SD"; [Show robust] = [Anomaly view] = "Median and MAD".
    Put each view's marks and annotation in its own container and set Dynamic Zone Visibility on each.
    Check your Tableau Public version supports Dynamic Zone Visibility; fallback is a filter on `view` = the parameter.
  Notes strip: both rules, the window, the threshold, the minimum move, and a source for every labeled event.
"""
# 1 Load libraries
from pathlib import Path
import re
import numpy as np
import pandas as pd
import shapefile
from PIL import ImageFont

HERE = Path(__file__).parent
OUT = Path.home() / "TableauData" / "Texas HHS Enrollment"
FONT = HERE / "fonts" / "OpenSans-Regular.ttf"      # copy it from Euro Tourism/fonts
MAP_X0, MAP_X1, MAP_Y0, MAP_Y1 = 760, 1260, 130, 640
SHP = HERE / "geo" / "cb_2024_us_county_5m.shp"
county = pd.read_csv(OUT / "hhs_county_stage2.csv")

# Layout constants, in sketch pixels (y grows DOWNWARD). Converted once in to_latlon().
CANVAS_W, CANVAS_H, UNIT = 1300, 805, 60
TX0, TX1, TY_TOP, TY_BOT = 80, 700, 130, 330        # trend panel
MX0, MX1, MY_TOP, MY_BOT = 80, 700, 400, 640        # mix panel
TB_PX = 12.35
TB_FONT = ImageFont.truetype(str(FONT), 1000)       # measured at 1000, scaled down


def tb_w(text):
    return TB_FONT.getlength(text) / 1000 * TB_PX


def to_latlon(df):
    df["lon"] = df["x_px"] / UNIT
    df["lat"] = (CANVAS_H - df["y_px"]) / UNIT       # pixels grow down, latitude grows up
    return df


def rect(df, x, y, w, h):
    """Explode each row into 4 corner rows. x, y = top-left corner."""
    parts = []
    for order, (dx, dy) in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)], start=1):
        p = df.copy()
        p["x_px"], p["y_px"], p["point_order"] = x + dx * w, y + dy * h, order
        parts.append(p)
    return pd.concat(parts, ignore_index=True)


def write_atomic(df, name):
    OUT.mkdir(parents=True, exist_ok=True)
    low = str(OUT.resolve()).lower()
    assert not any(t in low for t in ("icloud", "clouddocs", "dropbox", "onedrive")), "OUT is cloud-synced"
    final = OUT / name
    tmp = final.with_suffix(".csv.tmp")
    df.to_csv(tmp, index=False)
    tmp.replace(final)
    return final


# 2 Load data
monthly = pd.read_csv(OUT / "____")                  # which Stage 2 file holds one row per month?
mix = pd.read_csv(OUT / "____")                      # and which holds one row per month and group?
monthly["month"] = pd.to_datetime(monthly["month"])
mix["month"] = pd.to_datetime(mix["month"])
monthly = monthly.sort_values("month").reset_index(drop=True)
n = len(monthly)
assert n == mix["month"].nunique()


# 3 Trend line: months to x, caseload to y
# ASK YOURSELF: what divisor puts the first month exactly at TX0 and the last exactly at TX1?
# ASK YOURSELF: should the y axis start at zero? What does a truncated axis do to the look of a 3% drop?
monthly["idx"] = np.arange(n)
monthly["x_px"] = TX0 + monthly["idx"] / ____ * (TX1 - TX0)
vmin, vmax = ____, monthly["medicaid_caseload"].max()
monthly["y_px"] = TY_BOT - (monthly["medicaid_caseload"] - vmin) / (vmax - vmin) * (____)
# ASK YOURSELF: why is it TY_BOT minus something, not TY_TOP plus?
trend = monthly[["month", "x_px", "y_px", "medicaid_caseload"]].copy()
trend["poly_id"] = "trend"
trend["point_order"] = monthly["idx"] + 1
trend["layer"] = "trend_line"
trend["tooltip"] = trend["month"].dt.strftime("%b %Y") + ": " + trend["medicaid_caseload"].round(0).astype(int).map("{:,}".format)
assert trend["y_px"].between(TY_TOP, TY_BOT).all()
assert trend["x_px"].iloc[0] == TX0 and np.isclose(trend["x_px"].iloc[-1], TX1)


# 4 Preliminary band and anomaly markers
# ASK YOURSELF: the band is a rectangle behind the line. Which two x values bound it, and what is its width?
est = monthly[monthly["is_estimated"]]
x_left = ____                                         # first estimated month's x
band = rect(pd.DataFrame({"poly_id": ["est_band"]}), x_left, TY_TOP, ____, TY_BOT - TY_TOP)
band["layer"] = "est_band"
anom = monthly[monthly["is_anomaly"]][["month", "x_px", "y_px"]].copy()
anom["poly_id"] = "anom|" + anom["month"].dt.strftime("%Y-%m")
anom["point_order"], anom["layer"] = 1, "anomaly"
anom["tooltip"] = anom["month"].dt.strftime("%b %Y") + ": change beyond the stated threshold"
assert len(band) == 4
# PREDICT: how many anomaly markers should appear? Does it match your Stage 2 count?


# 5 Mix areas, as polygons
# ASK YOURSELF: which group goes at the bottom? What helps a reader compare shares across time?
order = ____                                          # list of group names, bottom to top
wide = mix.pivot(index="month", columns="group", values="share")[order]
cum = wide.cumsum(axis=1)
assert np.allclose(cum.iloc[:, -1], 1)
xs = TX0 + np.arange(n) / (n - 1) * (MX1 - MX0) + (MX0 - TX0)
H = MY_BOT - MY_TOP
areas = []
for g in order:
    upper, lower = cum[g].to_numpy(), (cum[g] - wide[g]).to_numpy()
    top = pd.DataFrame({"x_px": xs, "y_px": MY_BOT - upper * H})
    # ASK YOURSELF: why walk the upper edge forward and the lower edge BACKWARD? What does the polygon do if you don't?
    bottom = pd.DataFrame({"x_px": xs[____], "y_px": (MY_BOT - lower * H)[____]})
    poly = pd.concat([top, bottom], ignore_index=True)
    poly["poly_id"], poly["group"] = "mix|" + g, g
    poly["point_order"] = np.arange(1, len(poly) + 1)
    areas.append(poly)
mix_poly = pd.concat(areas, ignore_index=True)
mix_poly["layer"] = "mix_area"
assert (mix_poly.groupby("poly_id")["point_order"].count() == ____).all()
assert mix_poly["y_px"].between(MY_TOP - 1e-6, MY_BOT + 1e-6).all()


# 6 Axis text, aligned in Python
# ASK YOURSELF: Tableau centers a label on its point. To RIGHT-align, where does the point go? (see NAME_RIGHT in the tourism script)
ticks = pd.DataFrame({"text": ["0", f"{vmax/1e6:.1f}M"], "y_px": [TY_BOT, TY_TOP]})
ticks["x_px"] = (TX0 - 10) - ticks["text"].map(tb_w) / ____
years = monthly[monthly["month"].dt.month == 1][["month", "x_px"]].copy()
years["text"] = years["month"].dt.strftime("%Y")
years["y_px"] = TY_BOT + 18
years["x_px"] = years["x_px"]                         # ASK YOURSELF: centered already, or does it need an offset?
axis = pd.concat([ticks, years[["text", "x_px", "y_px"]]], ignore_index=True)
axis["poly_id"] = "axis|" + axis["text"]
axis["point_order"], axis["layer"] = 1, "axis_text"


# 7 Notes and frame
# ASK YOURSELF: which sentences does the dashboard make? Guard every claim with an assert, like the tourism script does.
latest, peak = monthly.iloc[-1], monthly.loc[monthly["medicaid_caseload"].idxmax()]
pct_below_peak = ____                                 # how far below the peak is the latest month, in percent?
assert 0 <= pct_below_peak < 100
note_text = f"{latest['month']:%b %Y} caseload is {pct_below_peak:.0f}% below the {peak['month']:%b %Y} peak"
notes = pd.DataFrame({"text": [note_text], "y_px": [TY_TOP - 14], "poly_id": ["note|peak"]})
notes["x_px"] = TX0 + notes["text"].map(tb_w) / 2
notes["point_order"], notes["layer"] = 1, "note"
frame = pd.DataFrame({"x_px": [0, CANVAS_W], "y_px": [0, CANVAS_H], "poly_id": ["frame|0", "frame|1"]})
frame["layer"], frame["point_order"] = "frame", 1


# 8 County map panel: real outlines from a Census boundary file (option A)
# Setup, once:  pip install pyshp   then   pip freeze > requirements.txt
# Download "2024 Cartographic Boundary File (SHP), County and Equivalent, 1:500,000" from Census
# (cb_2024_us_county_500k.zip), unzip it into  <project>/geo/  (NOT into drop/).
import re
import shapefile                                        # pyshp

MAP_X0, MAP_X1, MAP_Y0, MAP_Y1 = 760, 1260, 130, 640    # panel box, sketch pixels
SHP = HERE / "geo" / "cb_2024_us_county_500k.shp"
county = pd.read_csv(OUT / "____")                      # which Stage 2 file has one row per county?

# 8a Read the boundaries, keep Texas
# ASK YOURSELF: print([f[0] for f in sf.fields]). Which attribute holds the state, which the county, which the name?
sf = shapefile.Reader(str(SHP))
fields = [f[0] for f in sf.fields[1:]]
recs = [dict(zip(fields, r)) for r in sf.records()]
tx_idx = [i for i, r in enumerate(recs) if r["STATEFP"] == "____"]      # Texas's FIPS state code
assert len(tx_idx) == 254, len(tx_idx)

# 8b Join counties to outlines, two independent ways
# ASK YOURSELF: HHSC numbers Texas counties 1..254 alphabetically. Census county FIPS runs 001, 003, 005 ...
#   Can you write one as a formula of the other? Why is it risky to trust that formula alone?
# ASK YOURSELF: "De Witt" and "DeWitt" are the same county. Which characters must a name key ignore?
def norm(s):
    return re.sub(r"[^a-z]", "", s.lower())                              # blank filled: keep letters only
county = county[county["on_map"]].copy()                                  # changed: Stage 2 already computes this
county["fips_rule"] = (county["county_code"] * 2 - 1).astype(str).str.zfill(3)   # blank filled
by_name = {norm(recs[i]["NAME"]): i for i in tx_idx}
by_fips = {recs[i]["COUNTYFP"]: i for i in tx_idx}
county["shp_i_name"] = county["county"].map(lambda s: by_name.get(norm(s)))
county["shp_i"] = county["fips_rule"].map(by_fips)
print("name misses:", county.loc[county["shp_i_name"].isna(), "county"].tolist())   # expect []
assert county["shp_i_name"].notna().all() and county["shp_i_name"].is_unique         # new: the name join must be complete and one-to-one
assert county["shp_i"].notna().all()                                            # kept
county["shp_i"] = county["shp_i_name"]                                               # new: the name join decides the outline

KNOWN_FORMULA_MISMATCHES = {"Madison", "Marion", "Martin", "Mason", "Matagorda",
                            "Maverick", "McCulloch", "McLennan", "McMullen"}
off = set(county.loc[county["shp_i_name"] != county["shp_i"], "county"])
assert off == KNOWN_FORMULA_MISMATCHES, f"formula disagrees on a different set: {sorted(off ^ KNOWN_FORMULA_MISMATCHES)}"   # replaces the "all 254 agree" assert
# RESULT: the formula agrees on 245. The nine above are HHSC vs Census alphabetizing of the Mc counties; the name key is right.

# 8c Project longitude/latitude into the panel
# ASK YOURSELF: at Texas's latitude a degree of longitude is shorter than a degree of latitude. By what factor?
#   What does the map look like if you ignore that?
pts = np.vstack([np.array(sf.shape(int(i)).points) for i in county["shp_i"]])
lat0 = np.radians(pts[:, 1].mean())
px, py = pts[:, 0] * np.cos(____), pts[:, 1]
minx, maxx, miny, maxy = px.min(), px.max(), py.min(), py.max()
scale = min((MAP_X1 - MAP_X0) / (maxx - minx), (MAP_Y1 - MAP_Y0) / (____))
# PREDICT: once corrected, is Texas wider than tall, or taller than wide? By roughly how much?
assert ____ < (maxx - minx) / (maxy - miny) < ____, "aspect ratio looks wrong; check your longitude correction"


def project(lon, lat):
    x = MAP_X0 + (lon * np.cos(lat0) - minx) * scale
    y = MAP_Y1 - (lat - miny) * scale           # ASK YOURSELF: why MAP_Y1 minus, and not MAP_Y0 plus?
    return x, y


# 8d One polygon per county part
# ASK YOURSELF: why does each PART of a county (islands, coastline pieces) need its own poly_id and its own point_order?
# ASK YOURSELF: shapefile rings repeat the first point at the end. Tableau doesn't need it. How will you prove you dropped it?
rows = []
for _, c in county.iterrows():
    shp = sf.shape(int(c["shp_i"]))
    edges = list(shp.parts) + [len(shp.points)]
    for k in range(len(edges) - 1):
        ring = np.array(shp.points[edges[k]:edges[k + 1]])
        ring = ring[____]
        x, y = project(ring[:, 0], ring[:, 1])
        part = pd.DataFrame({"x_px": x, "y_px": y})
        part["poly_id"] = f"county|{int(c['county_code']):03d}|{k}"
        part["point_order"] = np.arange(1, len(part) + 1)
        part["county_code"] = int(c["county_code"])
        rows.append(part)
county_poly = pd.concat(rows, ignore_index=True)
county_poly["layer"] = "county"
assert county_poly["county_code"].nunique() == 254
assert county_poly["x_px"].between(MAP_X0 - 1e-6, MAP_X1 + 1e-6).all()
assert county_poly["y_px"].between(MAP_Y0 - 1e-6, MAP_Y1 + 1e-6).all()
first_last_same = county_poly.groupby("poly_id").apply(
    lambda g: bool(np.isclose(g[["x_px", "y_px"]].iloc[0], g[["x_px", "y_px"]].iloc[-1]).all()))
assert not first_last_same.any(), "some rings are still closed by a repeated point"
print(len(county_poly), "county rows")
assert len(county_poly) < 100_000, "too many points; simplify before Tableau chokes"

# 8e Color steps and tooltips
# ASK YOURSELF: equal-width bins or quantile bins? What does each one hide on a skewed share?
share_cols = [c for c in county.columns if c.startswith("share_")]
NBINS = ____
for c in share_cols:
    county["step_" + c[len("share_"):]] = pd.qcut(county[c], NBINS, labels=False, duplicates="drop")
step_cols = [c for c in county.columns if c.startswith("step_")]
county["tooltip"] = county["county"] + ": " + county["medicaid_caseload"].round(0).astype(int).map("{:,}".format) + " in caseload"
before = len(county_poly)
county_poly = county_poly.merge(county[["county_code", "county", "tooltip"] + share_cols + step_cols], on="county_code")
assert len(county_poly) == before, "merge changed the row count"
# ASK YOURSELF: with all the group shares in columns, how will a Tableau STRING parameter choose which one colors the map?


# 9 Checks
canvas = pd.concat([trend, band, anom, mix_poly, axis, notes, frame, county_poly], ignore_index=True)
canvas = to_latlon(canvas)
assert canvas[["lat", "lon"]].notna().all().all()
assert canvas["x_px"].between(0, CANVAS_W).all() and canvas["y_px"].between(0, CANVAS_H).all()
tt = canvas["layer"].isin(["trend_line", "anomaly", "county"])
assert canvas.loc[tt, "tooltip"].notna().all()
# ASK YOURSELF: derive the expected row count from your own layers. Do not paste the number from the output.
expected = n + 4 + len(anom) + len(order) * ____ + len(axis) + 1 + 2 + len(county_poly)
assert len(canvas) == expected, (len(canvas), expected)


# 10 Export to CSV
COLS = ["layer", "poly_id", "point_order", "group", "month", "text", "medicaid_caseload", "county", "county_code", "tooltip", "lat", "lon"] + share_cols + step_cols
print(write_atomic(canvas.reindex(columns=COLS), "____"))
print(canvas["layer"].value_counts())
