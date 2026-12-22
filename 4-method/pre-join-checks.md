# Method & Pre-Join Checks

## Find Step Notes (2026-12-22)
- **Primary research angle (Angle A):** Test whether esports prize-pool growth is driven more by rising prize per tournament or by tournament count.
- **Files inspected (via csv-viewer-online.github.io, not Excel):**
  - `HistoricalEsportData.csv`: 10,239 rows, 5 columns, `YYYY-MM-DD` dates, mixed earnings notation (integers, floats, scientific like `1.1e+07`), players `0–2134`, tournaments up to `172`.
  - `General EsportData.csv`: 669 rows, 8 columns, `YYYY` release years, `Genre`, `PercentOffline` on `0–1` with `NA`s, `TotalEarnings >= OfflineEarnings`.

## Pre-Join Checks (To Run in `2-transformations/`)
- Check for missing values, duplicate rows, date coverage, and `PercentOffline` definitions before joining.
- Verify game-name string parity (casing, punctuation, whitespace) between `HistoricalEsportData.csv` and `General EsportData.csv`.
- Flag `Players == 0` and `Tournaments == 0` rows before computing per-player or per-tournament ratios.
- Treat `PercentOffline` as a static game-level cohort attribute, not a year-by-year series.