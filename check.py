"""Compare the three voyages. Run with Python 3."""
import csv
from math import asin, cos, radians, sin, sqrt
from pathlib import Path


def angle(packed):
    n = int(packed)
    degrees, minutes = divmod(abs(n), 100)
    assert minutes < 60
    return radians((degrees + minutes / 60) * (-1 if n < 0 else 1))


def separation(row):
    a, b, x, y = [angle(row[k]) for k in ('lat_impresa', 'lat_gm', 'lon_impresa', 'lon_gm')]
    h = sin((a-b)/2)**2 + cos(a)*cos(b)*sin((x-y)/2)**2
    return 2*6371.0088*asin(sqrt(h))


with Path(__file__).with_name('john-wade.csv').open(encoding='utf8') as f:
    data = list(csv.DictReader(f))
assert len({(r['anio'], r['fecha_p511']) for r in data}) == len(data) == 39
for year in ('1851', '1852', '1853'):
    rows = [r for r in data if r['anio'] == year and r['lat_gm']]
    distances = [separation(r) for r in rows]
    print(year, len(rows), 'reports,', distances.count(0), 'exact, km range', round(min(distances),2), round(max(distances),2))
    assert max(abs(d - float(r['error_km'])) for d,r in zip(distances,rows)) < 0.01
    if year == '1852':
        assert distances.count(0) == 12 and round(max(distances),2) == 1.79
    else:
        assert min(distances) > 30
