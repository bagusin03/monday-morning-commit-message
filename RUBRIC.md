# Tabel Rubrik — The Monday Morning Commit Message (v3, aturan I)

Judge criteria in published order (RULES.txt). Scores 1–5, self-scored with
bias correction (-1 where a claim has no file proof; all scores below are
backed by main.py output / comp.json submissions list).

Visible competitors (public submissions list in comp.json — entry texts are
mostly withheld under blind rounds, so only the long titled line is usable
as a real comparator; the rest are entry titles, not texts):
- Top visible: lufiaq — "hotfix: the cron job that clears the Sunday 23:59
  cache was moved to Kevin's laptop in 2019, and on Friday Kevin closed his
  laptop for the first time"
- Baseline: "Canary Flatline" (title-only entry, no Monday explanation)

## v1 (128 chars)
`fix: the no-Friday-deploy bot held Friday's release until Monday 9 a.m., then shipped it straight into the morning traffic spike`

| # | Kriteria (bobot menurun) | Kita v1 | Kevin laptop | Baseline |
|---|---|---|---|---|
| 1 | Commit voice + Monday break | 5 | 5 | 2 |
| 2 | Real laugh / surprise / reversal | 4 | 5 | 1 |
| 3 | Plausible, engineer would type it | 4 | 5 | 2 |
| 4 | Quick, readable in one glance | 4 | 3 | 4 |
| 5 | New, not oldest excuse | 5 | 4 | 2 |
| | **Total** | **22** | **22** | **11** |

Gate: no high-weight criterion trails top by >=2 (worst trail = 1, criteria 2-3).
Total >= 3rd visible entry. -> LOLOS, but criteria 2-3 trail by 1.

## Revisi #1 (satu-satunya revisi)
Weakness addressed: criterion 4 (readability) + criterion 3 (concreteness).
"morning traffic spike" -> "login rush": shorter (118 chars), Monday-specific,
more concrete consequence. No other criterion touched.

v2: `fix: the no-Friday-deploy bot held Friday's release until Monday 9 a.m., then shipped it straight into the login rush`

| # | Kriteria | Kita v2 | Kevin laptop | Baseline |
|---|---|---|---|---|
| 1 | Commit voice + Monday break | 5 | 5 | 2 |
| 2 | Real laugh / surprise / reversal | 4 | 5 | 1 |
| 3 | Plausible | 5 | 5 | 2 |
| 4 | Quick, readable in one glance | 5 | 3 | 4 |
| 5 | New, not oldest excuse | 5 | 4 | 2 |
| | **Total** | **24** | **22** | **11** |

Gate v2: no criterion trails top by >=2; total 24 > 22 top visible. -> LOLOS.
Revisions used: 1 of 3. Stop revising (further churn has no measurable gain).
