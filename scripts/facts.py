"""Print the figures quoted in README.md, datapackage.json and FACT.md:  python3 scripts/facts.py"""
import csv, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "data"
Y = {int(r["year"]): r for r in csv.DictReader(open(D / "yearly.csv"))}
Q = list(csv.DictReader(open(D / "quarterly.csv")))
a, b = min(Y), max(Y)
g = lambda k: int(Y[b][k]) - int(Y[a][k])
for k in ("data_centres_gwh", "homes_gwh", "other_businesses_gwh", "total_gwh"):
    print(f"{k}: {Y[a][k]} in {a}, {Y[b][k]} in {b}, change {g(k)}, times {int(Y[b][k]) / int(Y[a][k]):.2f}, "
          f"share of growth {100 * g(k) / g('total_gwh'):.1f}%")
print("shares", {y: (r["data_centre_share_percent"], r["homes_share_percent"]) for y, r in Y.items()})
print("yearly growth, data centres %", {y: round(100 * (int(Y[y]["data_centres_gwh"]) / int(Y[y - 1]["data_centres_gwh"]) - 1), 1) for y in Y if y > a})
print("quarters at 25% or more", [(r["quarter"], r["data_centre_share_percent"]) for r in Q if float(r["data_centre_share_percent"]) >= 25])
falls = [r["quarter"] for p, r in zip(Q, Q[1:]) if int(r["data_centres_gwh"]) < int(p["data_centres_gwh"])]
print("quarters when data centre use fell:", falls, "| first", Q[0], "| latest", Q[-1])
