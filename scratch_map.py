from pathlib import Path
import re
import numpy as np
import pandas as pd
import shapefile

HERE = Path.cwd()
OUT = Path.home() / "TableauData" / "Texas HHS Enrollment"
MAP_X0, MAP_X1, MAP_Y0, MAP_Y1 = 760, 1260, 130, 640
SHP = HERE / "geo" / "cb_2024_us_county_5m.shp"
county = pd.read_csv(OUT / "hhs_county_stage2.csv")

# 8a Read the boundaries, keep Texas
# ASK YOURSELF: print([f[0] for f in sf.fields]). Which attribute holds the state, which the county, which the name?
sf = shapefile.Reader(str(SHP))
fields = [f[0] for f in sf.fields[1:]]
recs = [dict(zip(fields, r)) for r in sf.records()]
tx_idx = [i for i, r in enumerate(recs) if r["STATEFP"] == "48"]      # Texas's FIPS state code
assert len(tx_idx) == 254, len(tx_idx)

# 8b Join counties to outlines, two independent ways
# ASK YOURSELF: HHSC numbers Texas counties 1..254 alphabetically. Census county FIPS runs 001, 003, 005 ...
#   Can you write one as a formula of the other? Why is it risky to trust that formula alone?
# ASK YOURSELF: "De Witt" and "DeWitt" are the same county. Which characters must a name key ignore?
def norm(s):
    return re.sub(r"[^a-z]", "", s.lower())                              # blank filled: keep letters only
state_total = county["medicaid_caseload"].sum()      # all 255 rows, so "All groups" shares are of the statewide total
county = county[county["on_map"]].copy()                                  # changed: Stage 2 already computes this
county["fips_rule"] = (county["county_code"] * 2 - 1).astype(str).str.zfill(3)   # blank filled
by_name = {norm(recs[i]["NAME"]): i for i in tx_idx}
by_fips = {recs[i]["COUNTYFP"]: i for i in tx_idx}
county["shp_i_name"] = county["county"].map(lambda s: by_name.get(norm(s)))
county["shp_i_fips"] = county["fips_rule"].map(by_fips)
print("name misses:", county.loc[county["shp_i_name"].isna(), "county"].tolist())   # expect []
assert county["shp_i_fips"].notna().all() and county["shp_i_name"].is_unique         # new: the name join must be complete and one-to-one
assert county["shp_i_fips"].notna().all()                                          # kept
county["shp_i"] = county["shp_i_name"]                                               # new: the name join decides the outline

KNOWN_FORMULA_MISMATCHES = {"Madison", "Marion", "Martin", "Mason", "Matagorda",
                            "Maverick", "McCulloch", "McLennan", "McMullen"}
off = set(county.loc[county["shp_i_name"] != county["shp_i_fips"], "county"])
assert off == KNOWN_FORMULA_MISMATCHES, f"formula disagrees on a different set: {sorted(off ^ KNOWN_FORMULA_MISMATCHES)}"   # replaces the "all 254 agree" assert
# RESULT: the formula agrees on 245. The nine above are HHSC vs Census alphabetizing of the Mc counties; the name key is right.

# 8c Project longitude/latitude into the panel
# ASK YOURSELF: at Texas's latitude a degree of longitude is shorter than a degree of latitude. By what factor?
#   What does the map look like if you ignore that?
pts = np.vstack([np.array(sf.shape(int(i)).points) for i in county["shp_i"]])
lat0 = np.radians(pts[:, 1].mean())
px, py = pts[:, 0] * np.cos(lat0), pts[:, 1]
minx, maxx, miny, maxy = px.min(), px.max(), py.min(), py.max()
scale = min((MAP_X1 - MAP_X0) / (maxx - minx), (MAP_Y1 - MAP_Y0) / (maxy - miny))
print((maxx - minx) / (maxy - miny))
# PREDICT: once corrected, is Texas wider than tall, or taller than wide? By roughly how much?
assert 1.0 < (maxx - minx) / (maxy - miny) < 1.1, "aspect ratio looks wrong; check your longitude correction"


def project(lon, lat):
    x = MAP_X0 + (lon * np.cos(lat0) - minx) * scale
    y = MAP_Y1 - (lat - miny) * scale           # ASK YOURSELF: why MAP_Y1 minus, and not MAP_Y0 plus?
    return x, y

def ring_area(r):          # shoelace formula; positive means counter-clockwise
    x, y = r[:, 0], r[:, 1]
    return 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
ccw = 0
for i in county["shp_i"]:
    s = sf.shape(int(i)); edges = list(s.parts) + [len(s.points)]
    for a, b in zip(edges[:-1], edges[1:]):
        if ring_area(np.array(s.points[a:b])) > 0:
            ccw += 1
print("counter-clockwise rings (holes):", ccw)
assert ccw == 0, "counter-clockwise rings (holes) found; handle before Tableau"

# 8d One polygon per county part
# ASK YOURSELF: why does each PART of a county (islands, coastline pieces) need its own poly_id and its own point_order?
# ASK YOURSELF: shapefile rings repeat the first point at the end. Tableau doesn't need it. How will you prove you dropped it?
rows = []
for _, c in county.iterrows():
    shp = sf.shape(int(c["shp_i"]))
    edges = list(shp.parts) + [len(shp.points)]
    for k in range(len(edges) - 1):
        ring = np.array(shp.points[edges[k]:edges[k + 1]])
        while len(ring) > 3 and (ring[0] == ring[-1]).all():
            ring = ring[:-1]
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
def end_gap(g):
    a = g[["x_px", "y_px"]].iloc[0].to_numpy()
    b = g[["x_px", "y_px"]].iloc[-1].to_numpy()
    return float(np.hypot(*(a - b)))
gaps = county_poly.groupby("poly_id").apply(end_gap)

assert (gaps > 1e-6).all(), f"rings still closed by a repeated point: {gaps[gaps <= 1e-6].index.tolist()}"

src_points = sum(len(sf.shape(int(i)).points) for i in county["shp_i"])
assert len(county_poly) == src_points - len(gaps), f"expected {src_points - len(gaps)} rows, got {len(county_poly)}"
print(len(county_poly), "county rows;", len(gaps), "rings")
assert len(county_poly) < 100_000, "too many points; simplify before Tableau chokes"

# 8e Color steps and tooltips
# ASK YOURSELF: equal-width bins or quantile bins? What does each one hide on a skewed share?

NBINS = 5
from hhs_groups import ALL_LABEL, KEY2LABEL
views = [(ALL_LABEL, None)] + [(label, key) for key, label in KEY2LABEL.items()]
parts = []
for label, key in views:
    v = county[["county_code", "county", "medicaid_caseload"]].copy()
    v["share"] = (county["medicaid_caseload"] / state_total * 100 if key is None else county["share_" + key] * 100)
    v["step"] = pd.qcut(v["share"], NBINS, labels=False, duplicates="drop")
    v["group"] = label
    what = "of statewide caseload" if key is None else label.lower()
    v["tooltip"] = (v["county"] + ": " + v["share"].round(1).astype(str) + "% " + what + ", "
                    + v["medicaid_caseload"].round(0).astype(int).map("{:,}".format) + " average monthly caseload")
    parts.append(v)
views_df = pd.concat(parts, ignore_index=True)
assert len(views_df) == 7 * 254 and views_df["group"].nunique() == 7
assert views_df["step"].notna().all()
county_map = county_poly.merge(views_df, on="county_code")
assert len(county_map) == 7 * len(county_poly), "merge changed the row count"
print(views_df.groupby("group")["step"].nunique())
print(len(views_df), len(county_map))