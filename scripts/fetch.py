"""Download the electricity tables of Ireland's Central Statistics Office (CSO).
    python3 scripts/fetch.py        (standard library only)

Writes archive/MEC02.csv (data centres, by quarter), archive/MEC03.csv (homes, by year) and archive/sources.json.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/{}/{}/en"


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


ARCHIVE.mkdir(exist_ok=True)
files = []
for table in ("MEC02", "MEC03"):
    body = get(URL.format(table, "CSV/1.0"))
    if not body.lstrip(b"\xef\xbb\xbf").startswith(b'"STATISTIC"'):
        raise SystemExit(f"fetch: {table} is not the expected CSV")
    updated = json.loads(get(URL.format(table, "JSON-stat/2.0")))["updated"][:10]
    (ARCHIVE / f"{table}.csv").write_bytes(body)
    files.append({"name": f"{table}.csv", "url": URL.format(table, "CSV/1.0"), "bytes": len(body),
                  "sha256": hashlib.sha256(body).hexdigest(), "updatedByCso": updated})
(ARCHIVE / "sources.json").write_text(json.dumps(
    {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}, indent=2) + "\n")
print([(f["name"], f["bytes"], f["updatedByCso"]) for f in files])
