# Log of my tests with tools (Exercise 7)

**Data and question.** Kaggle Esports Earnings panel (`cleaned_esports_panel.csv`, 1998–2024, 2024 partial). Question: how do annual tournament counts compare with median prize per tournament over time?

**Before uploading to an online tool.** Public/aggregated esports dataset with no personal data. Datawrapper (free web plan): data is sent to the service; checked that PNG export works. Python (`matplotlib`): local execution in Jupyter.

**Where the results are.** Folder `tests/` of this repository. Real test dates are recorded below.

| Date | Tool or library (version, if known) | What I tried (chart and data) | Result (file or link) | Kept or dropped, and why |
| :--- | :--- | :--- | :--- | :--- |
| `2026-12-28` | Paper and pen | Two-panel sketch: tournament count bars vs. prize size over `1998–2024` (`2024` partial) | `tests/01-sketch.jpeg` | **Kept:** starting hypothesis and layout plan before plotting. |
| `2026-12-28` | Python, `matplotlib 3.11.2` | Two-panel plot of `Tournaments_num` (bars) and median `prize_per_tournament` (log line) from `cleaned_esports_panel.csv` | `tests/02-mpl-annual-test.png` (`tests/02-mpl-annual-test.ipynb`) | **Kept:** reproducible, preserves both scales, and reveals the U-shaped prize trend (dip in 2013–2015, rebound after 2015). |
| `2026-12-28` | Datawrapper (web app, free plan) | Dual-line chart of `median_prize` and `tournaments` on one linear axis from `annual_summary.csv` | *(not saved / superseded)* | **Dropped:** incompatible units (USD vs. count) squash tournament counts and hide log structure. |
| `2026-12-28` | Datawrapper (web app, free plan) | Single-series `tournaments` column chart from `annual_summary.csv` with `2024` partial-year note | [tests/03-dw-tournaments-test.png](https://datawrapper.dwcdn.net/DOs0d/1/) | **Kept:** clean styling and partial-year annotation; complements the two-panel `matplotlib` view. |

**Summary.** 4 logged attempts across 2 distinct tools (`matplotlib` and Datawrapper) plus the paper sketch. Kept for the project: sketch, `matplotlib` two-panel test, and Datawrapper single-series column test; dropped: the dual-line Datawrapper attempt.

**Use of AI in these tests.** Used AI assistants to help structure the `matplotlib` plotting snippet and critique chart choices/titles; verified the rendered outputs against `cleaned_esports_panel.csv` (checking the 2024 partial-year drop and log-scale prize curve).