# ROI and risks (Round 2)

Perspective: **Lexora Laboral** (the client) buying the verified case file as a service. All figures are estimates. The model is in [`../cost_estimation/roi_model.py`](../cost_estimation/roi_model.py); run `python cost_estimation/roi_model.py` to reproduce every number below.

> **Why the price changed from Round 1 (€750/month).** Research on 2 Dec 2026 found legal AI tools that already cover part of this workflow for €20–100 per lawyer per month (LAIER from €19.99, Maite.ai ~€100, Lexis+ AI €80–300). The offer is now an **entry offer priced per verified file with personal support**, cheaper per person than the cheapest competitor and positioned as a complement. See sections 1 and 4 and [`strategic_plan.md`](strategic_plan.md), sections 6–7.

## 1. Pricing: an entry offer built on price and a real person (decided on 3 Dec 2026)
All prices exclude VAT. The service is **only verified dismissal case files**, hosted by the consultant on EU servers.

| Option | Price | Cost per file | For whom |
|---|---|---|---|
| **First file free**, reviewed together in a 30-minute video call | €0 | — | Every new firm |
| **Pay per file** | €10 | €10 | Solo lawyers, occasional cases |
| **10-file bundle** (prepaid, valid 6 months) | €85 | €8.50 | Up to 10 cases a month |
| **Plan Despacho** | **€89/month, up to 20 files; €5 per extra file** | €4.45 | 11–30 cases a month |
| **Plan Volumen** | €249/month, up to 60 files; €4 per extra file | €4.15 | Labour advisory offices, trade-union legal services |

**Personal support included (the difference with a website nobody stands behind):** a named person (the consultant); a 1-hour start-up session where the firm's collective agreement and local holidays are loaded; WhatsApp or phone, Monday–Friday 9:00–18:00, answer within 4 business hours; a 30-minute monthly review with the partner. Included up to 1.5 h/month (Despacho) or 3 h/month (Volumen); €35/hour beyond. **Maintenance included:** bug fixes, AI model changes, yearly update of holidays and salary tables, re-running the tests after every change.

**Protections for both sides:**
- **Verification guarantee:** €20 credit on the next invoice for each green field confirmed as wrong (the lawyer reports it with the page; the consultant checks it); capped at that month's invoice. It never covers damages from the case (written in the terms, reviewed by a lawyer).
- **Paid in advance:** plans by direct debit at the start of the month; bundles prepaid. No unpaid invoices, no cash risk.
- **Founder price:** the first 10 firms keep their price for 12 months in exchange for a testimonial and 30 minutes of feedback a month.
- **No commitment for the firm:** it can stop any month.

### Why this pricing: entering a crowded market
- **Competitors are cheap and broad.** LAIER (€19.99 per user per month) already covers email, calendar, deadlines, contracts and a case file with facts and deadlines; Maite (€99–119 per user per month) covers analysis, drafting, case law and strategy; Iberley and Kleos analyse whole case files and extract deadlines.
- **So the offer competes on what they do not offer:** every fact checked by code against its page, exact payslip–contract–agreement cross-checks with the difference in euros, a deadline fail-safe, a record of who approved (CGAE duty to verify), specialisation in dismissals, and **a real person** with the firm's own agreement loaded.
- **And it costs less per person than the cheapest competitor:** Lexora (6 people, 21 files) pays €94/month ≈ **€15.70 per person**, less than one LAIER user. It **adds to** the tool the firm already uses; it does not replace it.
- **It is an entry price, reviewed as the product grows** (section 4).

## 2. Assumptions
| Assumption | Value | Source / note |
|---|---|---|
| New dismissal cases per month | 21 | Synthetic firm data; sensitivity 12 |
| Lawyer time saved per case | 1.3 / **1.85** / 2.4 h | Three scenarios in `research/case_file_volume_and_time.md` (2.6 h → 0.75 h central) |
| Value of a lawyer hour | €90 | Low end of public fee guides (conservative) |
| **Share of freed hours that become real value** | **50 %** | A freed hour is only money if it is billed or used for more cases. Sensitivity 25 % |
| Firm's internal time | 30 h × €90 = €2,700 | Training 6 people × 3 h + 1 lawyer × 2 h/week × 6 weeks |
| Timing | Month 1 free (first file + set-up); savings from month 3 | Shadow pilot first |

> **The benefit figures are hypotheses to measure in the pilot**: the case volume is synthetic, the time saved has not been measured with real files and the 50 % is an assumption.

## 3. Results for the firm (Plan Despacho, 21 files = €94/month)
| Scenario | Monthly benefit | Break-even | ROI 12 months | ROI 36 months |
|---|---|---|---|---|
| Conservative (1.3 h) | €1,228 | month 5 | 229 % | 597 % |
| **Central (1.85 h)** | **€1,748** | **month 4** | **368 %** | **892 %** |
| Optimistic (2.4 h) | €2,268 | month 4 | 507 % | 1,187 % |
| 12 cases/month (central, €89) | €999 | month 6 | 172 % | 484 % |
| Worst case (conservative, 25 %, 12 cases) | €351 | month 13 | −5 % | 105 % |

Central case, 12 months: €17,482 benefit vs €3,734 cost (€2,700 of the firm's own time + 11 × €94). **The firm's biggest cost is its own time learning to use the system, not the price.** Even the worst case pays back within 36 months.

## 4. Provider side: build time, income and price reviews
### Build time (estimates with AI-assisted coding, as the MVP was built)
| Module | Code | Testing, production and paperwork | Total | When |
|---|---|---|---|---|
| Read PDFs and scans (OCR) | 4–8 h | 10–20 h (real scans fail in many ways) | 14–28 h | Before selling |
| Madrid/court holidays + part-time workers | 5–10 h | included | 5–10 h | Before selling |
| Deadlines to the calendar (.ics) | 1–2 h | — | 1–2 h | Before selling |
| Hosting and one account per firm (login, data separation, backups, deletion, EU server) | 10–20 h | 10–20 h | 20–40 h | Before selling |
| Test with 20–30 real anonymised files vs. answers written by a lawyer | — | 20–40 h | 20–40 h | Before selling |
| Paperwork: DPA, terms, guarantee reviewed by a lawyer, self-employed registration | — | 5–10 h | 5–10 h | Before selling |
| Email-forward intake | 6–12 h | 8–12 h | 15–25 h | Months 3–5, if clients ask |
| Verified timeline | 6–12 h | 6–10 h | 12–22 h | Months 3–5, if clients ask |
| **Total** | **≈ 30–65 h** | **≈ 60–115 h** | **≈ 90–180 h** | |

The MVP took about 10 hours because it is a demo (4 fictitious text files, no users, no server, no real data). **Code is only about a third of the remaining work**; the rest is what turns a demo into something a firm can trust, which is exactly what is being sold.

**Not built (on purpose):** reading the firm's whole inbox (Google and Microsoft require a security review for apps that read email, and it means holding all the firm's correspondence: to be checked, but costly), court notifications (LexNET), contract review (generic, outside the niche) and case-law search. If a client wants them, the consultant recommends and implements LAIER or Maite as a service.

### Income (hypothesis: 1 new Plan Despacho client a month from month 3; before income tax)
| Month | Clients | Revenue/month | Net/month | Accumulated net | Support hours/month |
|---|---|---|---|---|---|
| 6 | 4 | €426 | €180 | €89 | 10 |
| 12 | 10 | €1,140 | €858 | €3,616 | 20 |
| 18 | 16 | €1,974 | €1,516 | €11,072 | 30 |
| 24 | 20 | €2,580 | €2,098 | €22,712 | 37 |

Costs: AI ≈ €0.25 per file (Google Flash models: $0.75 per million input tokens until 31 Dec 2026, $1.50 from 1 Jan 2027); self-employed flat rate €80/month + intergenerational equity mechanism (≈ €88.64) for the first 12 months, then by income (minimum ≈ €206/month); server/tools ≈ €60, accountant ≈ €50 and liability insurance ≈ €25 per month (these three are estimates). **No money is risked:** no upfront spending, the self-employed registration starts with the first client, and 3 clients cover the fixed costs.

**Honest reading:** counting the 90–180 build hours, **year 1 pays about €12–16 per hour; over two years about €34–39 per hour; from year 2 the running rate is about €57 per hour** (€2,098 for 37 h a month). Year 1 is an investment of time, not of money. To avoid earning too little in that year: build only what the first clients ask for, and combine it from day one with other income (workshops, implementing existing tools, quality review of AI-written content).

### Price roadmap linked to the first improvements (next weeks)
| Stage | When (estimate) | What the firm gets | Plan Despacho | Per file | 10-file bundle | Plan Volumen |
|---|---|---|---|---|---|---|
| **Launch** | After phase 1 (≈ 4–6 weeks part-time) | Verified case file from PDFs and scans, Madrid/court holidays, part-time workers, **deadlines straight to Outlook/Google Calendar**, personal support | **€89** | €10 | €85 | €249 |
| **Improvements 1b** | Months 3–5, if the first clients ask for them | + **email-forward intake** (forward the client's email, the file is created) + **verified timeline** | **€99 for new clients** | €12 | €95 | €279 |
| **Review** | 12 months or 10 clients, whichever first | + measured savings from real pilots | ≈ €109 for new clients | €12–15 | — | — |
| **Later modules** | Phase 2 | Wage claim, settlement check, severance, "ask the file", more case types | Sold as **separate modules** | | | |

- **Founders (first 10 firms) keep €89 for 12 months and get the 1b improvements at no extra cost**: early clients take the risk of a new provider, so they get the best deal. This builds trust and testimonials.
- **No money is lost with the improvements:** they cost only build time; running costs rise by a few euros a month (email-receiving service, estimate), covered by the first client.
- **Never more per person than the cheapest broad competitor while the product does one thing:** €99 for Lexora ≈ €17.30 per person, still below one LAIER user (€19.99).
- **Every January**, prices are updated by the consumer price index.

### Not verified yet
Whether firms would pay €89; whether LAIER (free version) or Iberley (trial) already catch the case_04 traps; real server, accountant and insurance costs; real support hours per client; current requirements of Google/Microsoft for email access.

### How the price changed
Round 1: €750/month. 2 Dec: €3,000 setup + €150/month. 3 Dec (morning): pilot + €600 + €15–20 per file. 3 Dec (final): entry offer above, after comparing what each competitor includes.

## 5. Risks (at least 6, from the risk register)
Full register: 26 risks scored probability × impact in [`../research/edge_cases_risk_register.md`](../research/edge_cases_risk_register.md).

| # | Risk | P×I before | What the MVP does today | Residual | Next step |
|---|---|---|---|---|---|
| 1 | **Automation bias:** the lawyer approves greens without looking (R20) | 9 | Approval blocked until every red item is reviewed; reviewer name required | 6 | Mandatory random spot-check of 1–2 greens |
| 2 | **Madrid regional/local holidays missing** in the deadline (R16) | 9 | Visible warning: "use the court calendar" | 3 | Court calendar per city |
| 3 | **False green:** a short quote matches by chance (R12) | 6 | Quote ≥ 10 characters and must contain the value | 2 | Double AI run and compare |
| 4 | Quote exists but is **interpreted wrongly** (R13) | 6 | "Marcar como dudoso" on green rows | 4 | Double run; lawyer-written test answers |
| 5 | **Client data** sent to a free AI tier or stored in traces outside the EU (R24, R25) | 6 | Fictitious data only; on-screen warning | 2 | Paid tier + DPA; mask LangSmith inputs or EU deployment |
| 6 | **Salary table from another year** (R14) | 6 | Written limitation | 6 | Compare table year with payslip year |
| 7 | Model changed or retired without notice (R22, happened in Round 1) | 6 | Fallback model list | 2 | Re-run test cases on every model change |
| 8 | **Business risk:** freed hours are not turned into value | — | — | — | Pilot measures billed hours, not only time saved |
| 9 | **Market risk:** cheaper tools already cover part of the workflow | — | — | — | Position as a complementary verification service; validate with 5–10 firms first |
| 10 | **Adoption:** staff stop using the tool (SilverTrust interview: 60 % → 4 users in a month) | — | — | — | Pilot measures weekly use; one internal champion |

## 6. What the pilot must measure to confirm this ROI
Minutes per case (before/after, same lawyer), % of fields correct against answers written by a lawyer who did not see the AI output, % of false alarms, 0 invented data accepted, weekly use, and **hours actually billed or reinvested**.
