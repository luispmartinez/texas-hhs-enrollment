"""
build_hhs_selectors.py
----------------------
Canvas CSV for the button selectors that replace Tableau's dropdown and toggle controls.
Same pattern as build_gender_book_view_selector.py: a swatch polygon plus a label per button.
A click on either one sets a string parameter through a parameter action (source field: label).

  group  : one row of buttons that drives the whole dashboard      -> p.Group
  method : which anomaly view the trend shows                      -> p.Show Method

Both selectors share one CSV. Each Tableau selector sheet filters on `selector`.
Active/inactive coloring stays in Tableau (IF [label] = [p.Group] THEN 'Active' ELSE 'Inactive' END),
as with Active Nav Color, so the CSV carries no color column.
Text alignment is computed here, not in Tableau.
"""
from pathlib import Path

import pandas as pd

from hhs_groups import ALL_LABEL, GROUP_LABELS, METHOD_LABELS

OUT = Path.home() / "TableauData" / "Texas HHS Enrollment"   # local disk, never iCloud


def write_atomic(df, name):
    """Write via temp file + rename so a crashed run never leaves a half-written extract."""
    OUT.mkdir(parents=True, exist_ok=True)
    low = str(OUT.resolve()).lower()
    assert not any(t in low for t in ("icloud", "clouddocs", "dropbox", "onedrive")), \
        "OUT is cloud-synced; Tableau can refresh blank extracts from evicted files"
    final = OUT / name
    tmp = final.with_suffix(".csv.tmp")
    df.to_csv(tmp, index=False)
    tmp.replace(final)
    return final


# Step A  Which buttons. INCLUDE_ALL puts the statewide view first, as the default landing view.
INCLUDE_ALL = False
GROUPS = ([ALL_LABEL] if INCLUDE_ALL else []) + GROUP_LABELS
SELECTORS = {"group": GROUPS, "method": METHOD_LABELS}     # each is one row, left to right

# Step B  Geometry, same units as the Gender Books selector. CHART_WIDTH is the one to tune by eye.
SWATCH_SIZE = .025
CHART_WIDTH = .05      # label width per character
TEXT_GAP = .1          # swatch edge to the left edge of its label
GAP = .3               # between buttons
PAD = .075             # margin so nothing touches the edge


def build_selector(name, labels):
    out, x = [], 0.0
    y = 0.0
    for lab in labels:
        width = len(lab) * CHART_WIDTH
        corners = [(1, x, y), (2, x + SWATCH_SIZE, y), (3, x + SWATCH_SIZE, y + SWATCH_SIZE),
                   (4, x, y + SWATCH_SIZE), (5, x, y)]
        for pid, lon, lat in corners:
            out.append(dict(key=f"{name}|{lab}|{pid}", selector=name, layer="selector_swatch",
                            point_id=pid, lon=lon, lat=lat, label=lab))
        # Tableau centers text on its point. Left-align by centering half a label width past the left edge.
        left = x + SWATCH_SIZE + TEXT_GAP
        out.append(dict(key=f"{name}|{lab}|label", selector=name, layer="selector_label",
                        point_id=None, lon=left + width / 2, lat=y + SWATCH_SIZE / 2, label=lab))
        x = left + width + GAP
    right = x - GAP
    out.append(dict(key=f"{name}|pad_left", selector=name, layer="padding", point_id=None,
                    lon=-PAD, lat=SWATCH_SIZE + PAD, label=None))
    out.append(dict(key=f"{name}|pad_right", selector=name, layer="padding", point_id=None,
                    lon=right + PAD, lat=-PAD, label=None))
    return out


rows_all = []
for sname, labels in SELECTORS.items():
    rows_all += build_selector(sname, labels)
selectors = pd.DataFrame(rows_all)

# Step C  Guards
assert selectors["key"].is_unique, "duplicate canvas key"
assert set(selectors.layer) == {"selector_swatch", "selector_label", "padding"}
for sname, labels in SELECTORS.items():
    n = len(labels)
    s = selectors[selectors.selector == sname]
    assert len(set(labels)) == n, f"{sname}: duplicate label"
    assert (s.layer == "selector_swatch").sum() == 5 * n, f"{sname}: 5 corner rows per button"
    assert (s.layer == "selector_label").sum() == n, f"{sname}: one label per button"
    assert set(s.loc[s.layer != "padding", "label"]) == set(labels), f"{sname}: labels drifted"
    for lab in labels:
        poly = s[(s.layer == "selector_swatch") & (s.label == lab)].sort_values("point_id")
        assert list(poly.point_id) == [1, 2, 3, 4, 5], f"{sname}/{lab}: corners out of order"
        assert (poly.iloc[0].lon, poly.iloc[0].lat) == (poly.iloc[-1].lon, poly.iloc[-1].lat), f"{sname}/{lab}: polygon not closed"
    # one row means buttons must not overlap: each swatch starts after the previous label ends
    sw = s[(s.layer == "selector_swatch") & (s.point_id == 1)].lon.tolist()
    lb = s[s.layer == "selector_label"]
    ends = [r.lon + len(r.label) * CHART_WIDTH / 2 for r in lb.itertuples()]
    assert all(sw[i + 1] > ends[i] for i in range(n - 1)), f"{sname}: buttons overlap"
assert selectors.lat.between(-90, 90).all() and selectors.lon.between(-180, 180).all(), "outside MAKEPOINT bounds"

# Step D  Output
out_path = write_atomic(selectors.round(4), "hhs_selectors.csv")
print(selectors.groupby(["selector", "layer"]).size())
print(out_path, selectors.shape)
