# Dashboard documentation

**File:** `dashboard/dashboard.pbix` (Power BI Desktop) · **Audience:** Chleo, managing partner (non-technical) · **Reading time:** about 2 minutes

**Dashboard title (the one message):** *"Lexora loses ~53 lawyer hours a month preparing case files, under 20-day deadlines, and unverified AI is already costing Spanish lawyers fines."*

## Metrics and why each one is there
The dashboard follows three questions: **A. what is the problem**, **B. why this use case**, **C. why trust the numbers**.

| # | Metric (visual) | Source | Question | Headline on the visual |
|---|---|---|---|---|
| 1 | Average preparation time per new case (card) + total preparation hours per month (line) | `cases.csv` (synthetic) | A | "Every new case costs ~2.5 lawyer hours before any billable work starts" |
| 2 | Share of small-firm lawyers whose time is less than half billable (card: 41.9 %) | Wolters Kluwer 2025 (public) | A | "The problem is sector-wide, not only Lexora's" |
| 3 | New cases in the Social jurisdiction, Q3 2025 (card: 115,342; +1.2 %) | CGPJ (public) | B | "Employment-law demand keeps growing while other jurisdictions fall" |
| 4 | Dismissal cases by business days left at intake (column chart, < 5 days in orange) | `cases.csv` (synthetic) | B | "1 in 6 dismissal clients arrives with fewer than 5 business days left" |
| 5 | Fines for AI-invented citations in Spanish courts (table) + share of case files with an inconsistency found late (card) | Court decisions (public) + `cases.csv` (synthetic) | C | "Unverified AI already costs lawyers fines: every fact must be checked against its source" |

Design rules applied (class of 24/11): position and length for the main numbers; one highlight colour (orange) on grey; headline titles, not labels; bars start at 0; no 3D; synthetic data labelled on every visual that uses it.

## Data model
- `cases` ← `data/synthetic/cases.csv` (252 rows, one per case)
- `context` ← `data/raw/context_public_figures.csv`
- `sanctions` ← `data/raw/ai_citation_sanctions_spain.csv`
- *(optional)* `cgpj_madrid` ← cleaned CGPJ file by judicial district

No relationships are needed: each visual uses one table.

## Measures (DAX)
```
Total cases = COUNTROWS(cases)
Avg prep hours = AVERAGE(cases[prep_hours_manual])
Prep hours per month = SUM(cases[prep_hours_manual])
Urgent dismissals = CALCULATE(COUNTROWS(cases), cases[urgent_lt5_business_days] = TRUE())
% urgent dismissals = DIVIDE([Urgent dismissals], CALCULATE(COUNTROWS(cases), LEFT(cases[case_type], 9) = "Dismissal"))
% late inconsistencies = DIVIDE(CALCULATE(COUNTROWS(cases), cases[late_inconsistency_found] = TRUE()), [Total cases])
```

## How to navigate
One page. Top row: cards (metrics 1, 2, 3). Middle: monthly preparation hours (line) and business days left (columns). Bottom: sanctions table and inconsistency card. Footer: sources and the label *"Firm data is synthetic (see data/README.md)"*.

## Screenshots
*(add `dashboard/screenshot_dashboard.png` after building)*

## Limits
The firm's figures are synthetic hypotheses that the pilot must measure. Public figures are national (CGPJ, surveys), not specific to one firm.

## Built version (1 Dec 2026)
`dashboard.pbix` + `screenshot_dashboard.png`. Four visuals (A–B–C):
| Visual | Headline | Block |
|---|---|---|
| Card: avg `prep_hours_manual` = 2.54 | Each case takes ~2.5 hours of manual preparation (central estimate 2.6 h, see `research/case_file_volume_and_time.md`) | A – problem |
| Line: sum of hours by `intake_month` | ~53 hours a month go into preparing case files | A – size |
| Columns: count of cases by `business_days_left_at_intake` | 1 in 6 dismissals arrives with fewer than 5 business days left (22/134 = 16.4 %) | B – relevance |
| Table: court sanctions | Spanish courts already fine lawyers for AI-invented citations | C – trust (real, sourced) |

Notes: visuals 1–3 use **synthetic data** (`data/synthetic/`, seed 42); the table uses real public cases (`data/raw/`, URLs in the CSV). The first month in the line chart is partial, which explains the low starting point. Non-dismissal cases have no deadline and are not plotted in the column chart.
