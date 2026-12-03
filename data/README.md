# Data

The capstone uses **public or synthetic data only**. No real firm, client or person appears anywhere in this repository.

| File | Type | What it is |
|---|---|---|
| `raw/context_public_figures.csv` | **Public / real** | Sector and court figures (CGPJ, CGAE, Wolters Kluwer, vLex, fee guides), each row with its source URL |
| `raw/ai_citation_sanctions_spain.csv` | **Public / real** | Spanish court sanctions for AI-invented case-law citations, with sources |
| `raw/cgpj_partidos_judiciales*.csv` | **Public / real** (to be added) | CGPJ statistics by judicial district and jurisdiction (datos.gob.es), cleaned with Codex |
| `synthetic/cases.csv` | **Synthetic** | 252 new cases at the fictitious firm *Lexora Laboral* (Dec 2025 – Nov 2026) |
| `synthetic/inquiries.csv` | **Synthetic** | 40 incoming client inquiries in Spanish, with the expected category (ground truth for the n8n POC) |

Regenerate the synthetic files: `python scripts/generate_synthetic_data.py` (fixed seed, same result every time).

## Assumptions behind the synthetic data (validated on 1 Dec 2026)
| # | Assumption | Value used | Validation status |
|---|---|---|---|
| A1 | New cases per month at a 6-person employment-law firm (3 lawyers) | ~21 (≈ 7 per lawyer) | **Not validated**: no public source. Hypothesis to confirm in discovery interviews. Sensitivity: the ROI is also shown at 12 cases/month |
| A2 | Manual preparation of a new case file | average ≈ 2.5 h in the sample (1–6.5 h); generated as 0.7 h of cross-checks + pages ÷ 40 pages/h, with pages ≈ N(75, 30) | **Estimate with sources** (Round 2 update): typical dismissal file 60–90 pages, careful review 40–80 pages/h; three scenarios 2.3 / 2.6 / 2.9 h. See `research/case_file_volume_and_time.md`. Sensitivity: 2 h |
| A3 | Client contacts the firm 1–19 business days after the dismissal | Uniform | Assumption. **Legal rule validated:** 20 business days counted from the day after the effective date; Saturdays, Sundays and holidays excluded; August counts for dismissals (art. 59.3 ET, art. 103 LRJS, art. 182 LOPJ, Supreme Court case law) |
| A4 | Case files where an inconsistency is found late | ~12 % | **Not validated**: assumption to measure in the pilot |
| A5 | Business-day calendar | Weekends + national holidays + 24 and 31 December | **Validated** for national rules. Missing: regional/local holidays of the court's seat, and the suspension of the deadline while the conciliation request is pending (max. 15 business days) |

The synthetic data shows the **shape** of the problem. The numbers are hypotheses, not findings, and the dashboard labels them as such.
