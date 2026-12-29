# What we asked the AI to build (specification v1.0)

The input is a list of rows from the gold table. One row = one squad in one week:

`{"squad": "Payments", "week": "2026-W52", "attempts": 10, "failed": 2}`

- **R1.** `failure_rate(rows, squad)` gives all failed attempts of the squad, divided by all attempts of the squad, over all weeks together. Round to 3 decimals.
- **R2.** If the squad has no attempts, or if the squad does not exist, `failure_rate` gives `None`. We do not know the rate, so we do not say 0.
- **R3.** If the same squad and week is in the list twice, only the **last** row counts. (A job can run twice.)
- **R4.** `latest_week(rows)` gives the week that is the latest in time, also around New Year.
- **R5.** `most_attempts(rows, n)` gives the names of the `n` squads with the most attempts, highest first. Equal? Then in alphabetical order.
