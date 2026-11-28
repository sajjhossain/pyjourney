import csv,json
from pathlib import Path
p=Path(__file__).parent
x=json.loads((p/'weather_clean.json').read_text())
y=list(csv.DictReader((p/'weather_clean.csv').open()))
assert len(x)==len(y)==3
assert len({r['time'] for r in x})==3
assert sorted(float(r['temperature_c']) for r in x)==[0,20,21]
for r in x:
    assert abs(float(r['temperature_f'])-(float(r['temperature_c'])*9/5+32))<1e-8
for r in y:
    assert any(r['time']==str(z['time']) and float(r['temperature_c'])==float(z['temperature_c']) and float(r['temperature_f'])==float(z['temperature_f']) for z in x)
print('Weather fixture acceptance checks passed.')
