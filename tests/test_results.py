"""Проверки для исходного файла AISchool. Запустите после analysis.py."""
import json
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
path = root / "data" / "data_power. Time series.csv"
df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
out = root / "reports"
m = json.loads((out / "metrics.json").read_text(encoding="utf8"))
t = pd.read_csv(out / "hour.csv")
s = df.Global_active_power
assert len(pd.read_csv(out/"test.csv")) == 672
for lag, name in [(24,"MAE вчера"),(168,"MAE неделю назад")]:
    error = (s-s.shift(lag)).abs().tail(672).mean()
    assert abs(error-m[name]) < .001
print("OK")
