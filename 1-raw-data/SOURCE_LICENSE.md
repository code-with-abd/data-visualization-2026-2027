# Raw Data Sources & Licences

Keeping all files in this directory unmodified. Recording transformations in `../2-transformations/` and exporting chart-ready tables to `../3-chart-data/` etc.

## Primary Dataset
- **Title:** Esports Earnings (`rankirsh/esports-earnings`)
- **Source / URL:** https://www.kaggle.com/datasets/rankirsh/esports-earnings/data
- **Files:** `HistoricalEsportData.csv` (10,239 rows, 5 columns, `YYYY-MM-DD` dates), `GeneralEsportData.csv` (669 rows, 8 columns, `YYYY` release years; holds static `PercentOffline` on `0–1` with `NA`s)
- **Declared Licence:** CC0: Public Domain (as shown on the Kaggle Data Card License section on 2026-12-22)
- **Terms of Use:** Kaggle platform terms (https://www.kaggle.com/terms) alongside the dataset page above
- **Download Date:** 2026-12-22
- **Inspection Method:** Inspected via web CSV viewer (`csv-viewer-online.github.io`), not opened or saved in Excel
- **Notes / Caveats:** Reported tournament prize pools are not entitled to represent total revenue, salaries, sponsorships, media rights, or publisher/in-game economics. Because `PercentOffline` is game-level in `GeneralEsportData.csv` rather than time-varying per date, treat it as a static cohort attribute if joined. Pre-join checks (missing values, duplicates, date coverage, `PercentOffline` definitions, and join keys) are tracked in `../4-method/` and `../2-transformations/`.