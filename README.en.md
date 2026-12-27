# Hourly load & forecasting

[Download ZIP](https://github.com/davron-davronov/energy-demand-forecasting/archive/refs/heads/main.zip) · [Dataset](data/data_power.%20Time%20series.csv) · [Source](data/SOURCE.md)

[Русский](README.md) · [Python](analysis.py) · [Notebook](analysis.ipynb) · [Report in Russian](reports/analysis.pdf)

Rolling hourly forecasts using a 24-hour lag achieve MAE 37.08 versus 42.53 for a 168-hour lag over the last 672 hours. Check other periods.

![Overview](reports/chart1.png)

## Run

Extract the ZIP first. The source CSV is included. On Windows with Python 3.10, double-click run.bat. It creates a virtual environment, installs dependencies and runs the analysis and tests. Internet access is required for package installation. Alternatively, from the project directory in a Python 3.10 virtual environment:

```sh
python -m pip install -r requirements.txt
python run.py
```

Results are in reports/. PDF and Excel files are snapshots. To use the optional notebook, install JupyterLab separately.
