# Cost analysis (Round 1 estimate)

> **Updated on 3 Dec 2026 (Round 2): why the price changed.** This file is the Round 1 estimate of the effort to build all three use cases (≈ €6,300 at €300/day); it is still useful as a measure of the consultant's own build effort. The **price to the client** has changed. Market research on 2–3 Dec found legal AI tools that are cheap and broad (LAIER €19.99 per user per month covers email, calendar, deadlines, contracts and a case file; Maite €99–119 per user). A new provider cannot win on breadth or on a large upfront fee, so the entry offer is **only verified dismissal files with a real person behind them**: first file free with a 30-minute call, €10 per file, a 10-file bundle at €85, or **€89/month for up to 20 files** (≈ €15.70 per person for a 6-person firm, less than one LAIER user), personal support and maintenance included, paid in advance, no commitment. It is an **entry strategy**: prices are reviewed at 12 months or 10 clients, new modules are sold separately and measured savings justify higher prices. **Price roadmap with the first improvements:** €89 at launch (verified case file from PDFs + deadlines straight to the calendar); €99 for new clients when email-forward intake and the verified timeline arrive (months 3–5); about €109 at 12 months or 10 clients. The first 10 firms (founders) keep €89 for 12 months and get the improvements at no extra cost. Improvements cost build time, not money. Details, build time and ROI: [`../docs/roi_and_risks.md`](../docs/roi_and_risks.md). The AI prices in section 2 are the Round 1 figures (Gemini 2.5 Flash). The Round 2 figure is about €0.25 per file, with current Flash prices and a safety margin; it is in `roi_and_risks.md`.

Scope priced: verified case file (use case 1) + deadline calculator (use case 2) + inquiry triage (use case 3), set up for one 6-person firm, up to a pilot-ready system. Consulting-conversation level: every figure has an explicit assumption.

## 1. Upfront cost (build)
Day rate: **€300/day** (assumption). Spanish AI-automation freelancers on Malt list roughly €250–€445/day (e.g. profiles at €250, €300, €320, €445).

| Work package | Days |
|---|---|
| Discovery: map the firm's intake process, documents, deadlines | 2 |
| Use case 1: extraction with quotes + deterministic verification | 5 |
| Use case 2: deadline and severance calculator with the court calendar | 2 |
| Use case 3: inquiry triage workflow (n8n) | 2 |
| Security and GDPR setup: provider DPA, EU hosting, access control, logging | 2 |
| Testing on ~30 anonymised past cases + evaluation in LangSmith | 3 |
| Training the team and handover | 1.5 |
| **Subtotal** | **17.5 days → €5,250** |
| Contingency (20 %) | €1,050 |
| **Total upfront** | **≈ €6,300** |

## 2. Monthly running cost
| Item | Assumption | €/month |
|---|---|---|
| LLM API (Gemini 2.5 Flash: $0.30 per 1M input tokens, $2.50 per 1M output tokens) | ~21 cases × ~35k input + 1.5k output tokens ≈ $0.015/case; ~100 inquiries ≈ $0.001 each; ×10 safety margin | ≈ 5 |
| LangSmith Plus | 2 seats × $39 (10k traces/month included) | ≈ 72 |
| n8n Cloud Starter | 2,500 executions/month, billed monthly | 24 |
| Power BI Pro | 2 users × $14 (Chleo + office administrator) | ≈ 26 |
| Hosting of the MVP app | Small EU virtual server (assumption, to verify) | ≈ 10 |
| Maintenance and support | 1 consultant day per month | 300 |
| **Total running cost** | | **≈ €440/month** |

Currency assumption: 1 USD ≈ 0.92 EUR (to check on the day of the proposal).

**Why the paid Gemini tier is assumed (not the free one):** under the Gemini API terms, content sent to unpaid services can be used to improve Google's products and may be read by human reviewers, and Google asks users not to submit confidential or personal data there. In the EEA the paid-service data terms also apply to the unpaid quota (terms effective 23 March 2026), but for client documents under professional secrecy the firm should use a billed Cloud project with a data-processing agreement. The cost difference is a few euros a month.

## 3. Value side (input for the ROI in Round 2)
| Assumption | Value |
|---|---|
| New cases per month | ~21 (synthetic data, to be confirmed by the firm) |
| Manual case-file preparation today | 2.3 / **2.6** / 2.9 h per case (conservative / central / optimistic; 65–85 pages at ~40 pages/h + cross-checks; see `research/case_file_volume_and_time.md`) |
| Time with the system (letter + red items + spot-checks) | 1.0 / **0.75** / 0.5 h per case (hypothesis to measure in the pilot) |
| Lawyer hours freed per month | 27 / **39** / 50 h |
| Value of a lawyer hour | €90–200 (public fee guides); use €90 to be conservative |

The full ROI (12 and 36 months, break-even) is calculated in Round 2. The biggest uncertainty is how many freed hours become billable hours, so the pilot must measure it.

## 4. What is not included
Lawyer time during the pilot, legal review of the GDPR documentation by the firm's counsel, VAT, and custom integration with a case-management tool.

## Sources
- Gemini 2.5 Flash pricing (ai.google.dev, via developersdigest.tech): https://www.developersdigest.tech/models/gemini-2-5-flash
- LangSmith pricing: https://www.langchain.com/langsmith-pricing
- n8n pricing (CloudZero summary of n8n.io/pricing): https://www.cloudzero.com/blog/n8n-pricing/
- Power BI pricing: https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing
- Freelance day rates, Malt Spain (examples): https://www.malt.com/profile/adriansanchezquijada · https://www.malt.com/profile/danimena1 · https://www.malt.com/profile/ivanruizquintero
- Employment lawyer fees: https://cuantomecuesta.com/es/abogado/
