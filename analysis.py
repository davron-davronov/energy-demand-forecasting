from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
path = ROOT / "data" / "data_power. Time series.csv"
df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
print("Размер таблицы", df.shape)

df["dt"] = pd.to_datetime(df.dt)
power = df.set_index("dt").Global_active_power.sort_index()
assert power.index.is_unique and power.notna().all()
assert power.index.to_series().diff().dropna().eq(pd.Timedelta(hours=1)).all()
profile = power.groupby(power.index.hour).mean().to_frame("mean")
weekday = power.groupby(power.index.dayofweek).mean().to_frame("mean")
month = power.resample("MS").mean().to_frame("mean")

# Каждый час берём уже известные значения за сутки и неделю до него.
assert len(power) >= 24 * 35
test = pd.DataFrame({"actual": power, "yesterday": power.shift(24),
                     "last_week": power.shift(168)}).tail(28 * 24)
day_error = (test.actual - test.yesterday).abs().mean()
week_error = (test.actual - test.last_week).abs().mean()
print("Средняя абсолютная ошибка", round(day_error, 2), round(week_error, 2))

# Порог определяем по истории до теста, чтобы не заглядывать в будущее.
limit = power.iloc[:-len(test)].quantile(.99)
peaks = test.loc[test.actual > limit]
tables = {"hour": profile, "weekday": weekday, "monthly": month, "test": test, "peaks": peaks}
metrics = {"Часы": len(power), "Час максимума": int(profile["mean"].idxmax()),
           "Часы выше порога": len(peaks), "MAE вчера": day_error, "MAE неделю назад": week_error,
           "Тестовые часы": len(test), "Порог 99%": limit}


import json
out = ROOT / "reports"
out.mkdir(exist_ok=True)
for name, table in tables.items():
    table.to_csv(out / (name + ".csv"), encoding="utf-8-sig")
result = {}
for key, value in metrics.items():
    if hasattr(value, "item"):
        value = value.item()
    result[key] = round(value, 3) if isinstance(value, float) else value
(out / "metrics.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf8")
print(result)
