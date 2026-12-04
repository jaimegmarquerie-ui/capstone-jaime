# Round 1 decision

## Feedback received
- No written feedback from the instructor had arrived by the Round 2 submission (4 Dec 2026).
- The changes below come from my own review after the Round 1 presentation and from market research on 2 Dec 2026.

## Decision: KEEP the sector and use case · CHANGE the pricing and the positioning

## What changed and why
- **Sector, client and use case: kept.** Small employment-law firm (Lexora Laboral), verified case file as the MVP.
- **Positioning: changed.** Market research on 2 Dec 2026 found legal AI tools that already cover part of the workflow for €20–100 per lawyer per month (LAIER from €19.99, Maite.ai ~€100, Lexis+ AI €80–300). The project is no longer presented as a standalone product but as a **verification layer** and an implementation service that works alongside those tools: every fact checked against its source by code, exact cross-document calculations, deadline fail-safe, approval record.
- **Pricing: changed.** Round 1 assumed €750/month (and ≈ €6,300 of build effort). Comparing what each competitor includes (LAIER €19.99 per user: email, calendar, deadlines, contracts, case file; Maite €99–119 per user: analysis, drafting, case law), the project cannot win on breadth. The entry offer is **only verified dismissal files, with a real person behind them**: first file free with a 30-minute call, €10 per file, €85 for 10, or **€89/month for up to 20 files** (≈ €15.70 per person for Lexora), personal support and maintenance included, paid in advance, no commitment. It is an **entry strategy for a crowded market**: prices are reviewed at 12 months or 10 clients and as new modules are added. **Price roadmap with the first improvements:** €89 at launch (verified case file from PDFs + deadlines straight to the calendar); €99 for new clients when email-forward intake and the verified timeline arrive (months 3–5); about €109 at 12 months or 10 clients. The first 10 firms (founders) keep €89 for 12 months and get the improvements at no extra cost. Improvements cost build time, not money. (see `docs/roi_and_risks.md`).
- **Realism: changed.** The time saved is now given as three scenarios (2.6 h → 1.0 / 0.75 / 0.5 h per file) instead of one figure, and the ROI counts only 50 % of freed hours as value. All benefit figures are hypotheses to measure in the pilot.

## What Round 2 deepens
- MVP: verified case file (Streamlit app; 25/25 tests; case_04 with two traps and a distractor).
- ROI and risks with the new pricing; EU AI Act; GDPR (hosted service); deployment plan with a shadow pilot; growth annex with calendar export, email-forward intake and verified timeline (`docs/strategic_plan.md`).
