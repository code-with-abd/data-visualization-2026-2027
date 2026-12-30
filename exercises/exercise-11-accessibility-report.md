# Accessibility Report (Exercise 11)

Checked against WCAG 2.x reference thresholds (**4.5:1** for text; **3:1** for large text and essential chart parts). Ratios are **not rounded up** (for example, `2.992:1` does not meet `3.0:1`).

## Chart 1: Tournaments per year & Median prize per tournament (1998–2024)
1. **The chart**
   - Before the check (audit log): [tests/02-mpl-annual-test.png](../tests/02-mpl-annual-test.png)
   - After the fix (final PDF): [charts/02-mpl-annual-final.png](../charts/02-mpl-annual-final.png)
   - Title: *Tournaments per year & Median prize per tournament (1998–2024)*
2. **Contrast** (Tool: [tests/accessibility_audit.py](../tests/accessibility_audit.py), WCAG 2.x relative luminance formula)
   | Pair (each part against the colour next to it) | Colours | Ratio | Reference (WCAG) | Result |
   | :--- | :--- | :--- | :--- | :--- |
   | Text (titles, labels, ticks) on white | `#000000` on `#FFFFFF` | `21.000:1` | `4.5:1` | passes |
   | Axes spines on white | `#000000` on `#FFFFFF` | `21.000:1` | `3:1` | passes |
   | Blue series on white | `#4472C4` on `#FFFFFF` | `4.719:1` | `3:1` | passes |
   | Orange series on white (before fix) | `#ED7D31` on `#FFFFFF` | `2.771:1` | `3:1` | does not pass |
   | Orange series on white (after fix) | `#8A3B08` on `#FFFFFF` | `7.750:1` | `3:1` | passes |
   | Gridlines on white | `#E7E7E7` on `#FFFFFF` | `1.237:1` | not needed: decorative | not changed (see 5) |
3. **Colour-blind safety**
   - Checked: separate panels encode distinct metrics (bars vs. line with markers), no red-against-green encoding, plus full-severity linear-RGB CVD simulation in [tests/accessibility_audit.py](../tests/accessibility_audit.py).
   | Kind of colour-blindness | Blue becomes | Orange becomes | Text becomes | Blue on `#FFFFFF` | Orange on `#FFFFFF` |
   | :--- | :--- | :--- | :--- | :--- | :--- |
   | Protanopia (no red cones) | `#4C7AC7` | `#524700` | `#000000` | `4.27:1` | `9.29:1` |
   | Deuteranopia (no green cones) | `#386EC2` | `#655904` | `#000000` | `5.03:1` | `7.04:1` |
   | Tritanopia (no blue cones) | `#008591` | `#982832` | `#000000` | `4.41:1` | `7.82:1` |
   - Result: both series remain distinguishable by panel layout, markers, and hue across all three simulations, and all marks stay above `3:1` on white.
4. **Alternative text**
   - **Short description:** Two-panel chart: annual esports tournament counts (bars) and median prize per tournament on a log scale (line), 1998–2024 (2024 partial).
   - **Long description:** Two-panel chart from the Kaggle Esports Earnings dataset (1998–2024, with 2024 flagged as a partial year). The left panel shows annual tournament counts rising sharply in the 2010s, peaking in 2019–2022, and dropping in 2024. The right panel shows median prize per tournament on a logarithmic USD axis with a U-shaped dip around 2013–2015 before rebounding.
5. **What I changed after the check (or why not)**
   - **Orange series (fixed):** Replaced `#ED7D31` (`2.771:1`) with `#8A3B08` (`7.750:1`) and exported [charts/02-mpl-annual-final.png](../charts/02-mpl-annual-final.png) for the PDF while retaining [tests/02-mpl-annual-test.png](../tests/02-mpl-annual-test.png) as the before-check log.
   - **Gridlines (not changed):** `#E7E7E7` (`1.237:1`) is decorative reference framing; exact values come from the axes and long description.

## Chart 2: Esports Tournaments Peaked in 2019–2022 Before Dipping
1. **The chart**
   - Before the check (audit log): [tests/03-dw-tournaments-test.png](../tests/03-dw-tournaments-test.png)
   - After the fix (final PDF): [charts/03-dw-tournaments-final.png](../charts/03-dw-tournaments-final.png)
   - Title: *Esports Tournaments Peaked in 2019–2022 Before Dipping*
2. **Contrast** (Tool: [tests/accessibility_audit.py](../tests/accessibility_audit.py), WCAG 2.x relative luminance formula)
   | Pair (each part against the colour next to it) | Colours | Ratio | Reference (WCAG) | Result |
   | :--- | :--- | :--- | :--- | :--- |
   | Title on white | `#000000` on `#FFFFFF` | `21.000:1` | `4.5:1` | passes |
   | Subtitle on white | `#181818` on `#FFFFFF` | `17.756:1` | `4.5:1` | passes |
   | Axis text on white | `#888888` on `#FFFFFF` | `3.545:1` | `4.5:1` | does not pass |
   | Bars on white (before fix) | `#18A1CD` on `#FFFFFF` | `2.992:1` | `3:1` | does not pass |
   | Bars on white (after fix) | `#1287AD` on `#FFFFFF` | `4.122:1` | `3:1` | passes |
   | Gridlines on white | `#E7E7E7` on `#FFFFFF` | `1.237:1` | not needed: decorative | not changed (see 5) |
3. **Colour-blind safety**
   - Checked: single-series column chart (no red-against-green encoding), bar height and year labels convey values independently of colour, plus full-severity linear-RGB CVD simulation in [tests/accessibility_audit.py](../tests/accessibility_audit.py).
   | Kind of colour-blindness | Bars become | Text becomes | Bars on `#FFFFFF` |
   | :--- | :--- | :--- | :--- |
   | Protanopia (no red cones) | `#7385AF` | `#000000` | `3.68:1` |
   | Deuteranopia (no green cones) | `#5F77AD` | `#000000` | `4.44:1` |
   | Tritanopia (no blue cones) | `#009294` | `#000000` | `3.79:1` |
   - Result: bar contrast stays above `3:1` on white in all three simulations.
4. **Alternative text**
   - **Short description:** Column chart: annual recorded esports tournaments from 1998 to 2024, peaking in 2019–2022 before dipping in 2024.
   - **Long description:** Single-series column chart of annual recorded esports tournaments from 1998 to 2024. Counts stay low before 2010, climb through the 2010s to peak above 6,000 per year in 2019–2022, and fall to roughly 2,650 in 2024 (explicitly marked as a partial year).
5. **What I changed after the check (or why not)**
   - **Bars (fixed):** Darkened `#18A1CD` (`2.992:1`) to `#1287AD` (`4.122:1`) in Datawrapper and exported [charts/03-dw-tournaments-final.png](../charts/03-dw-tournaments-final.png) for the PDF while retaining [tests/03-dw-tournaments-test.png](../tests/03-dw-tournaments-test.png) as the before-check log.
   - **Axis text (not changed):** `#888888` (`3.545:1`) is below `4.5:1` under the course's reference thresholds; kept as-is from the Datawrapper layout, with values also readable from the long description.
   - **Gridlines (not changed):** `#E7E7E7` (`1.237:1`) is decorative.