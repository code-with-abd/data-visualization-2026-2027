\# Exercise 4 - Quality Assessment and Data Cleaning Report



\*\*Dataset:\*\* Esports Earnings (`rankirsh/esports-earnings`)  

\*\*Research angle:\*\* Test whether esports prize-pool growth is driven more by rising prize per tournament or by tournament count.  

\*\*Notebook:\*\* `2-transformations/01\_audit\_clean.ipynb`  

\*\*Raw source:\*\* `1-raw-data/` (`HistoricalEsportsData.csv`, `GeneralEsportData.csv` — unmodified; CC0 / Public Domain, downloaded 2026-12-22)



\## 1. Cleaning Plan (Written Before Cleaning)



Inspected the raw files on `csv-viewer-online.github.io`, skimmed the tables, tested filters, and ran structural/null checks on the full tables before mutating anything.



| Problem | Task (checklist item) | Priority |

| :--- | :--- | :--- |

| Mixed earnings formatting (including scientific notation) and explicit typing | Type and format: parse numeric columns safely with `errors="coerce"`, verify `0` failed coercions | 1 |

| Missing `PercentOffline` values in `GeneralEsportData.csv` (`61/669` rows, `9.12%`) | NULL values: flag missingness as a static cohort attribute; do not impute blindly | 2 |

| `Earnings > 0` with `Players == 0` (`174` rows) and boundary year `2024` partial coverage | Domain / validity checks: add `flag\_\*` indicators and guard division ratios with `NaN` | 3 |

| Game-name parity and potential duplicate records before left join | Disambiguation, then duplicates: normalize `game\_key` without overwriting raw `Game`, check duplicates last | Last |



\## 2. Cleaning Log (Step-by-Step)



`1-raw-data/` remains untouched. Versioned snapshots and exports are written outside the raw folder.



| Step | What changed | Rows or cells affected | File version (before → after) |

| :--- | :--- | :--- | :--- |

| 1 | Typed audit \& guarded ratios: parsed numeric fields, added `Year`, `game\_key`, `flag\_\*` columns, and `prize\_per\_tournament` / `prize\_per\_player` (`NaN` where denominator ≤ `0`). Checked exact row duplicates (`0` removed). | `10,239` rows (added audit, flag, and ratio columns) | `1-raw-data/HistoricalEsportsData.csv` → `2-transformations/snapshots/historical\_v2\_typed\_flagged.csv` |

| 2 | Verified `game\_key` lookup alignment on `GeneralEsportData.csv` (`0` duplicate lookup keys removed—verify against `audit\_receipt.json`) and left-joined attributes; added `flag\_missing\_percent\_offline`. | `0` rows dropped; `10,239` rows preserved (`0` unmatched games) | `2-transformations/snapshots/historical\_v2\_typed\_flagged.csv` → `3-chart-data/cleaned\_esports\_panel.csv` |

| 3 | Exported audit artifacts: wrote `unmatched\_games.csv` (`0` rows) and `audit\_receipt.json`. | Summary receipt + unmatched log | `3-chart-data/audit\_receipt.json`, `3-chart-data/unmatched\_games.csv` |



\## 3. Before and After



Repository artifacts:

\- \*\*Raw (untouched):\*\* `1-raw-data/HistoricalEsportsData.csv`, `1-raw-data/GeneralEsportData.csv`

\- \*\*Snapshot:\*\* `2-transformations/snapshots/historical\_v2\_typed\_flagged.csv`

\- \*\*Exports:\*\* `3-chart-data/cleaned\_esports\_panel.csv`, `3-chart-data/unmatched\_games.csv`, `3-chart-data/audit\_receipt.json`



| Metric | Before (`1-raw-data/`) | After (`3-chart-data/cleaned\_esports\_panel.csv`) |

| :--- | :--- | :--- |

| Historical rows | `10,239` | `10,239` |

| General lookup rows | `669` | `669` (lookup table joined by `game\_key`) |

| Failed earnings coercions | `0` | `0` (verified) |

| Negative earnings rows | `0` | `0` (verified) |

| Exact duplicates removed | `0` | `0` (verified) |

| Unmatched historical game titles | `0` | `0` (verified) |

| `Earnings > 0` with `Players == 0` | `174` | `174` (flagged; `prize\_per\_player` set to `NaN`) |

| `PercentOffline` NAs (General) | `61` (`9.12%`) | `61` (flagged; `100%` coverage on top 25 earning games) |



\*\*Chart / visual note:\*\* No rows were dropped during cleaning, so annual totals are unchanged. Any chart using `prize\_per\_player` should note that zero-player rows are masked (`NaN`), and any offline/online cohort breakdown should annotate `PercentOffline` as static and missing for `9.12%` of titles.



\## 4. Limits of Data



\- \*\*Prize pools vs. total industry economics:\*\* Tournament earnings exclude team salaries, sponsorships, media rights, publisher revenue, and in-game spending.

\- \*\*Imputation policy:\*\* No missing values were imputed (no mean, median, or interpolation estimates). `PercentOffline` nulls remain un-imputed and flagged.

\- \*\*Static `PercentOffline` grain:\*\* `PercentOffline` is a game-level summary in `GeneralEsportData.csv`, not a time-varying annual series.

\- \*\*Zero-player entries:\*\* `174` rows have positive earnings with `Players == 0`; ratios are guarded with `NaN` rather than silently fabricating denominators.

\- \*\*Boundary-year truncation:\*\* Historical dates run `1998-01-01` to `2024-10-01`, so `2024` is a partial year and should not be read as a full-year contraction without labeling.

