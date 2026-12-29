# Data quality log - my_expenses.csv (2,075 records, 4 Sep 2023 - 7 Dec 2026)

| # | Issue | Resolution | Where |
|---|---|---|---|
| 1 | All rows labelled "Estimated" | Cannot be changed honestly. Disclosed as a limitation; `data_basis` column added. | expenses_clean.csv |
| 2 | Laptop (92,000) and 7 semester fees (43,750) distort Academic Supplies | Kept, flagged with `is_one_off`. Reported with and without them (Academic mean 5,403 -> 472; skew 3.38 -> 2.02). | expenses_clean.csv |
| 3 | No category is normal (Shapiro p<0.001) | `log_amount` added. Social/Extracurricular becomes normal on log scale (p=0.21); Misc and Refreshments become near-symmetric (skew 0.17, 0.11). Q2 will test raw and log scale. | expenses_clean.csv |
| 4 | Daily totals extremely skewed (skew 11.1) | `daily_totals.csv` has `total_pkr` and `routine_total_pkr`. Only 8 of 792 days carry a one-off. Q3 population = daily totals, tested with and without those 8 days. | daily_totals.csv |
| 5 | Only 792 of 1,191 calendar days recorded | 230 missing weekdays + 169 weekend days; largest gaps are Jul-Aug 2025 (13 and 10 days), consistent with semester breaks. Documented as a limitation; no days invented. | report |
| 6 | Commute minutes only on inbound trips; return fare differs on 59% of days | `commute_trips.csv`: 509 trips with inbound fare, return fare and round-trip fare. Rickshaw rides (no time recorded) excluded from Q4/Q5. Correlation is r=0.520 (inbound) and r=0.521 (round trip), so conclusions are robust. | commute_trips.csv |

Integrity checks: no duplicate IDs or rows, no nulls in core fields, no non-positive amounts, row count unchanged (2,075), all 509 inbound trips matched to a return trip, all transport fares multiples of 5 PKR.
