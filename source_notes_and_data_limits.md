# Source Notes and Data Limits

The dataset comes from the World Bank's World Development Indicators (updated November 11, 2026) and tracks ILO figures for vulnerable employment (`SL.EMP.VULN.ZS`), which measures contributing family workers and own-account workers as a percentage of total employment. Even though the CSV includes empty columns going back to 1960, actual numbers only start in 1991.

A few things in the file require careful filtering:
* **Missing entries:** Out of 266 rows, 31 are completely blank across every year, and 36 have no data for 2025 (leaving 230 entries with 2025 values).
* **Mixed groupings:** The spreadsheet mixes individual countries together with regional and income-group averages like "World" (`WLD`) or "Africa Eastern and Southern" (`AFE`), so those aggregate rows have to be separated out before comparing individual countries.
* **Survey coverage:** Because figures rely on national labor force surveys and census records that vary in frequency and definition across countries, cross-country comparisons for nations with less frequent local surveys should be read with caution.