# Strategic plan: deployment, pilot and growth (Round 2)

## 1. Goal
Take the verified case file from MVP to daily use at *Lexora Laboral* safely, measuring real value before scaling, and turn it into a repeatable service for similar firms.

## 2. Deployment plan
| Phase | Duration | What happens | Exit criterion (go / no-go) |
|---|---|---|---|
| 0 · Preparation | 2 weeks | DPA signed before the first file, firm's account on the hosted service (EU), DPIA, firm holidays and salary tables loaded, 20–30 anonymised past files with answers written by a lawyer blind to the AI output | Checklist in `gdpr_documentation.md` §11 complete; accuracy ≥ 90 % on the test files |
| 1 · **Shadow pilot** | 3 weeks | 1 lawyer prepares new dismissal files **the usual way** and the system runs in parallel; differences are reviewed weekly with Chleo | 0 invented data accepted; ≥ 90 % fields correct; false alarms ≤ 20 % |
| 2 · Assisted pilot | 3 weeks | The same lawyer works **with** the system (reviews reds, spot-checks greens); minutes per file measured | ≤ 1 h per file; the lawyer keeps using it in week 6; hours freed and used recorded |
| 3 · Rollout | 2 weeks | All lawyers; 3 h training each; one internal champion; support by email | Partner sign-off |
| 4 · Operation | Ongoing | Monthly review: accuracy, use, incidents; re-test on every model change | Quarterly risk-register review |

**Why "shadow" first:** the firm keeps working exactly as before while we compare the system with the lawyer's result. Nothing depends on the AI until the numbers prove it. This answers Chleo's fear directly.

## 3. Roles
| Who | Responsibility |
|---|---|
| Chleo (partner) | Sponsor; weekly pilot review; go/no-go decisions |
| Pilot lawyer | Uses the system; writes test answers; reports errors |
| Consultant | Setup, adaptation, tests, training, support |
| Data protection adviser | DPIA, DPAs, privacy notice |

## 4. KPIs (dashboard)
Minutes per file · % fields correct · % false alarms · invented data accepted (target 0) · missed deadlines (target 0) · weekly use · hours freed and **hours billed or reinvested** (the ROI depends on it; see `roi_and_risks.md`).

## 5. Change management
Start with one volunteer lawyer; show the time saved in the weekly review; keep the old way available during the pilot; train on limits, not only on features (why greens must be spot-checked). Lesson from the SilverTrust interview: a tool used by 60 % of staff fell to 4 users in a month, so the pilot measures use, not only accuracy.

## 6. Market reality (research of 2 Dec 2026)
- **Competitors already exist and are cheap:** Maite.ai (~€100/month per lawyer; smart case files, timelines, risks), LAIER (from €19.99/month; extracts deadlines from email and calendar), Iberley IA (up to 10 documents per query, detects contradictions), Lexis+ AI (€80–300/month), Kleos (risks and deadlines from case documents), plus GenIA-L, Vincent AI, Allegra, SOFIA, Prudencia.ai and, for large firms, Harvey.
- **Even expensive tools make mistakes:** a Stanford study (Magesh et al., *Journal of Empirical Legal Studies*, 2025) found that Lexis+ AI and Thomson Reuters' tools hallucinated 17–33 % of the time, and general chatbots 58–82 % on legal queries (legal research in the US, not data extraction).
- **The market is still early:** 33.6 % of Spanish companies with 10+ employees used AI in Q1 2026 (INE); two out of three still do not, and lack of knowledge is the main barrier.

**Strengths:** every fact verified by code; exact cross-document calculations that find money (salary differences); fail-safe deadline; coverage report; mandatory approval with a record (CGAE duty to verify); adapted to each firm; the firm controls its data.
**Weaknesses (honest):** does one thing; no legal database; still green (4 fictitious cases, no PDF, national holidays only, full-time only); depends on one person; more expensive per function; only pays off with volume.
**To verify before claiming it to a client:** whether commercial tools perform the same checks. Test: give them case_04 and see if they catch both traps and the effect date.

## 7. How we enter the market
- **Service, not software:** implement existing tools with a verifiable review procedure, train the team, explain compliance (CGAE, GDPR, AI Act) and build custom only what the tools do not cover, such as this verification layer.
- **Target client:** employment-law firms and **labour advisory offices (gestorías)** with > 15 cases a month; to validate: legal services of trade unions. Not for solo lawyers with few cases (a €20–100 tool is better for them).
- **Entry offer (decided on 3 Dec 2026, to validate with the first firms; prices without VAT):** first file free, reviewed together in a 30-minute call; €10 per file; 10-file bundle €85; **Plan Despacho €89/month (20 files, €5 extra)**; Plan Volumen €249/month (60 files, €4 extra). Personal support included (named person, WhatsApp/phone, collective agreement loaded, monthly review; 1.5 h/month, €35/h beyond), maintenance included, verification guarantee as invoice credit, paid in advance, founder price for the first 10 firms, no commitment. Hosted by the consultant on EU servers.
- **Why this pricing:** competitors are cheap and broad (LAIER €19.99 per user covers email, calendar, deadlines, contracts and a case file). The offer competes on depth (every fact verified, exact cross-checks, deadline fail-safe, approval record), specialisation in dismissals and **a real person**, and costs less per person than the cheapest competitor (Lexora: €94/month ≈ €15.70 per person). It complements those tools. **It is an entry strategy with a price roadmap:** €89 at launch (case file from PDFs + deadlines to the calendar); **€99 for new clients when email-forward intake and the verified timeline arrive** (months 3–5), with founders keeping €89 for 12 months and getting the improvements free; ≈ €109 at 12 months or 10 clients; later modules sold separately (`roi_and_risks.md`, section 4).
- **Other services (separate):** diagnosis €150–300, workshop €300–600, implementation of an existing tool (e.g. LAIER, Maite) €800–1,500.
- **Reducing "it depends on you":** the firm can export all its case files and approvals at any time; standard technology; documented code kept in escrow for clients; written support procedure; a partner who can cover holidays or illness.

### Validation before building more
| When | What | Why |
|---|---|---|
| Weeks 1–2 | 5–10 twenty-minute conversations with employment lawyers and gestorías; test Maite, LAIER, Iberley and Prudencia with case_04 | Check the problem exists as imagined and the advantage is real |
| Weeks 3–8 | Growth phase 1 + deadlines to calendar; first files free with one firm and real files | One real case with measured figures |
| Month 3 | First paying clients (founder price); email-forward intake and verified timeline if they ask for them | Income and references |
If the conversations show there is not enough demand, we learn it early and cheaply and switch to plan B: implementation, training and quality review of AI-generated content.

---

## Annex · Growth plan (how the product keeps growing and stands out)
The engine stays the same: **the AI extracts, code checks and calculates, the lawyer approves.** Each phase reuses it.

### Phase 1 · Make it usable for real (≈ 65–130 h, about 4–6 weeks part-time, estimate)
1. **PDF and scanned documents** (OCR with a quality score per page).
2. **Madrid and court holidays**; field "date of the SMAC conciliation request" (suspends the deadline).
3. **Part-time workers** in the agreement comparison; check that the **salary-table year** matches the payslip year.
4. **Mandatory random review of 1–2 greens** before approval (against automation bias).
5. Detect **documents from another client** (different name) and **duplicates**.
6. **Double AI run** and comparison (if they disagree → red).
7. Test with **20–30 real anonymised files**, answers written by a lawyer blind to the AI output. Metrics: % correct, % false alarms, 0 invented data accepted, time saved.
8. Secure production: paid AI provider with DPA, EU hosting, masked traces, user roles.
9. **Deadlines to the calendar:** export verified deadlines as an .ics file that the lawyer adds to Outlook or Google Calendar (1–2 h; no special permissions).

### Phase 1b · Easier intake (months 3–5, only if the first clients ask for it)
1. **Email-forward intake:** each firm gets its own address (e.g. expedientes@…); the lawyer forwards the client's email with the documents and the case file is created (15–25 h). It gives most of the value of an email integration **without reading the firm's inbox**: no access to all its correspondence and no security review by Google or Microsoft for inbox access (to be checked).
2. **Verified timeline** brought forward from phase 2 (12–22 h).

**What we deliberately do not build:** full inbox reading and prioritisation, court notifications (LexNET), contract review and case-law search. Competitors such as LAIER and Maite already do them well and cheaply; if a client wants them, we implement those tools as a service. Total build time of phases 1 and 1b: ≈ 90–180 h with AI-assisted coding, of which only 30–65 h (about a third) is code; the rest is testing with real files, hosting and paperwork (`roi_and_risks.md`, section 4).

### Phase 2 · More value with the same engine
1. **"Ask the file":** answers only from the documents, with verified quote and page; if there is no support, "Not found in the N pages read". A 30–90-page file fits entirely in the model; retrieval (RAG) only for hundreds of pages or for searching across all the firm's files.
2. **Summaries** per document and an executive summary, each sentence with a verified quote (unsupported sentences shown struck through).
3. **Wage claim** for differences with the collective agreement (the difference is already calculated).
4. **Settlement check** (does the final payment match payslips and contract?).
5. **Severance calculation** (including the mixed regime for contracts before 2012).
6. **More case types:** objective dismissals, sanctions, holidays, work-life balance, transfers, sick leave/accidents, harassment, collective dismissals, each with its verified deadlines.
7. **List of missing documents** + draft email to the client asking for them.
8. **Draft SMAC conciliation request** filled in from the file.
9. **Form alerts** in the dismissal letter (e.g. facts without a specific date), always as a warning for the lawyer, never as a legal conclusion.
10. Seniority cross-check with the employment history (transfers between companies).

### Phase 3 · Legal knowledge without building a legal database
- **Do not build** a database of laws and case law (very expensive; others already have it).
- **Own structured data** that others do not maintain: salary tables of the collective agreements clients use most, holiday calendars by city, deadlines by type of action.
- **Integrate with existing copilots** (e.g. LAIER, usable from AI assistants) and link the articles cited to official sources (BOE, CENDOJ).

### How each weakness is addressed
| Weakness | Answer |
|---|---|
| Does one thing | Specialisation + calendar, email-forward intake and timeline (phase 1–1b) + neighbouring tasks with the same engine (phase 2) |
| No legal database | Own structured data + integration with copilots (phase 3) |
| Still green | Phase 1 + real anonymised test set + red-team tests |
| Depends on one person | Code handed over, standard tech, client-owned installation, written support, partner |
| More expensive per function | €89/month for the whole firm (≈ €15.70 per person), first file free, reviewed as the product grows |
| Only pays off with volume | Target gestorías, mid-size firms, trade-union legal services |
