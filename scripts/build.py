"""Build data/ from archive/: how much of Ireland's electricity goes to data centres.
    python3 scripts/build.py        (standard library only)

Years are the sum of four quarters, so they can differ from the CSO's own yearly figure by 1 GWh.
"""
import collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
A, OUT = ROOT / "archive", ROOT / "data"
ALL, DC, REST = "All metered electricity consumption", "Data centres", "Customers other than data centres"


def stop(msg):
    raise SystemExit("build: " + msg)


def rows(table):
    with open(A / f"{table}.csv", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


quarter = collections.defaultdict(dict)
for r in rows("MEC02"):
    if r["UNIT"] != "GWh":
        stop(f"unexpected unit {r['UNIT']}")
    quarter[r["Quarter"]][r["Electricity Consumption"]] = int(r["VALUE"])
if set(next(iter(quarter.values()))) != {ALL, DC, REST}:
    stop("the user groups have changed")
for q, v in quarter.items():
    if abs(v[ALL] - v[DC] - v[REST]) > 1:
        stop(f"{q}: the parts don't add up")
if min(quarter) != "2015Q1" or len(quarter) != 4 * (int(max(quarter)[:4]) - 2015) + int(max(quarter)[-1]):
    stop("a quarter is missing")

homes, total = {}, {}
for r in rows("MEC03"):
    if r["Counties & Dublin Postal Districts"] == "All Counties and Dublin Postal Districts":
        if r["Sector"] == "10 Residential":
            homes[int(r["Year"])] = int(r["VALUE"])
        elif r["Sector"] == "All sectors":
            total[int(r["Year"])] = int(r["VALUE"])

OUT.mkdir(exist_ok=True)
with open(OUT / "quarterly.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["quarter", "data_centres_gwh", "other_users_gwh", "total_gwh", "data_centre_share_percent"])
    for q, v in sorted(quarter.items()):
        w.writerow([f"{q[:4]}-{q[4:]}", v[DC], v[REST], v[ALL], f"{100 * v[DC] / v[ALL]:.1f}"])

with open(OUT / "yearly.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "data_centres_gwh", "homes_gwh", "other_businesses_gwh", "total_gwh",
                "data_centre_share_percent", "homes_share_percent"])
    for y in range(2015, int(max(quarter)[:4]) + 1):
        qs = [quarter.get(f"{y}Q{i}") for i in (1, 2, 3, 4)]
        if None in qs:
            break
        d, t = sum(q[DC] for q in qs), sum(q[ALL] for q in qs)
        if y not in homes:
            stop(f"no figure for homes in {y}")
        if abs(t - total[y]) > 3:
            stop(f"{y}: the two CSO tables disagree ({t} and {total[y]})")
        w.writerow([y, d, homes[y], t - d - homes[y], t, f"{100 * d / t:.1f}", f"{100 * homes[y] / t:.1f}"])
print(f"{len(quarter)} quarters to {max(quarter)}, years to {y}")
