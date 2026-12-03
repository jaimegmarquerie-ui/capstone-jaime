# How big is a dismissal case file, and how long does it take to prepare?

*Added in Round 2 (2 Dec 2026). It replaces the "synthetic" label on the 2.9 h per case used in Round 1 with a sourced, transparent estimate.*

**Honest caveat:** there is **no public statistic** on pages per dismissal case in Spain. The figures below combine (a) documents the law or practice requires, (b) real documents we measured, and (c) clearly marked estimates. The pilot with the firm must measure the real figure.

## 1. Documents in a dismissal case file
Practical guides agree on the core set: employment contract, recent payslips, dismissal letter, conciliation record (SMAC) and any related communication (asesor.legal checklist).

| Document | Min pages | Max pages | Basis |
|---|---|---|---|
| Dismissal letter | 1 | ~10 | Templates are 1 page (wonder.legal). But a generic letter can make the dismissal unfair: courts require the specific facts and dates (vLex case summary), so disciplinary letters are often several pages. Max = estimate. |
| Contract + extensions / amendments | 2 | ~15 | Estimate. |
| Payslips | 1 | 12+ (1 page each) | **Verified:** the daily salary for severance is computed from the payslips of the last 12 months (loentiendo.com). |
| Employment history (vida laboral) | 1 | 4+ | Often one sheet (okdiario/Talent24h); a real example has 4 pages (Scribd). Grows with the number of jobs. |
| Collective agreement | — | **~32** | **Measured:** the Madrid "Oficinas y Despachos" agreement 2022-2024 runs from p. 3 to p. 34 of BOCM no. 192 (13 Aug 2022), including salary tables (Annexes I–III) and the disciplinary code (arts. 46–51). |
| Objective (economic) dismissal: company accounts + technical report | +20 | +100 | **Verified** that they are filed (a real case file lists accounts for two years; Universidad de Zaragoza TFM annex). Pages = estimate. |
| Private detective report | 0 | 150+ | **Verified:** one report attached 152 photographs (Economist & Jurist). |
| Emails and WhatsApp | 0 | dozens–hundreds | Accepted as evidence; the Supreme Court treats email as documentary evidence (STS 23 June 2020, cited by cuestioneslaborales.es). Volume = estimate. |

**Scale check from a real judgment:** in STS 4544/2024 (objective dismissal, Juzgado de lo Social nº 42 de Madrid), the dismissal letter is at folio 6, salary evidence at folios 52-58 and 64-79, and the settlement at folios 59-63: more than 80 folios for these items alone.

## 2. Three case profiles (estimate built from the table)
| Profile | Documents | Pages |
|---|---|---|
| Simple (disciplinary, short seniority) | 5–7 | 10–20 |
| **Typical** (12 payslips, agreement, emails) | 15–25 | **60–90** |
| Complex (economic dismissal or detective report) | 30+ | 150–400+ |

## 3. Time saved per case: three scenarios (estimate)
One method for all scenarios: **manual time = pages ÷ 40 pages/h + cross-checks**; **time with the system = read the dismissal letter + review red items + spot-check green items + approve**. Fixed for all: 40 pages/h (low end of the 40–80 pages/h review range, Enterprise DNA, because extraction with cross-checks is slower than classification), **€90/h** (low end of Spanish employment-lawyer fee guides) and **21 new cases/month** (synthetic, to be confirmed by the firm).

| | Conservative | **Central** | Optimistic |
|---|---|---|---|
| Pages in the file | 65 | **75** | 85 |
| Reading at 40 pages/h | 1.6 h | **1.9 h** | 2.1 h |
| Cross-checks (salary, agreement, seniority, deadline) | 0.7 h | **0.7 h** | 0.8 h |
| **Manual time per case** | **2.3 h** | **2.6 h** | **2.9 h** |
| Time with the system | 1.0 h | **0.75 h** | 0.5 h |
| **Saving per case** | **1.3 h (−57 %)** | **1.85 h (−71 %)** | **2.4 h (−83 %)** |
| Value per case (× €90) | €117 | **€167** | €216 |
| Hours freed per month (× 21) | 27 h | **39 h** | 50 h |
| Value per month | €2,457 | **€3,496** | €4,536 |
| Value per year | €29,484 | **€41,958** | €54,432 |

Cross-check: the conservative −57 % is close to the **55 % average reduction** that Thomson Reuters reports for its AI assistant (vendor claim). Market context: 62 % of legal professionals saved 6–20 % of their weekly time with AI (Wolters Kluwer Future Ready Lawyer 2026).

**Sensitivity (central saving of 1.85 h per case):**
| Cases per month | 12 | **21** | 30 |
|---|---|---|---|
| Value per year | €23,976 | **€41,958** | €59,940 |

| Value of a lawyer hour | **€90** | €120 | €150 |
|---|---|---|---|
| Value per year | **€41,958** | €55,944 | €69,930 |

**Biggest caveat:** a freed hour is only worth money if the firm bills it (more clients or more billable work). The pilot must measure both the time saved and how much of it becomes billable.

## 5. Implication for the MVP demo
Round 1 sample cases have 3 pages, below even the "simple" profile. Round 2 adds **case_04, a "typical" file of ~10 documents and ~30–35 pages**, including an extract of the collective-agreement salary table, so the demo shows the problem at realistic scale. (Not 80 pages: the free Gemini tier is unreliable with very long prompts, and the demo lasts 2 minutes.)

## Sources
- Document checklist: https://asesor.legal/?p=399866
- Dismissal letter template (1 page): https://www.wonder.legal/es/modele/carta-despido-disciplinario
- Generic letter → unfair dismissal: https://vlex.es/tags/carta-despido-procedente-856656
- 12 payslips for the daily salary: https://loentiendo.com/como-calcular-indemnizaciones-por-despido/
- Employment history: https://talent24h.okdiario.com/?p=15373 · https://es.scribd.com/document/1074367259/h
- Madrid "Oficinas y Despachos" agreement 2022-2024, BOCM 13/08/2022: https://www.bocm.es/boletin/CM_Orden_BOCM/2022/08/13/BOCM-20220813-1.PDF
- Case file with company accounts: https://zaguan.unizar.es/record/88733/files/TAZ-TFM-2016-1303_ANE.pdf
- Detective report with 152 photos: https://www.economistjurist.es/?p=157934
- Email/WhatsApp as evidence: https://www.cuestioneslaborales.es/la-prueba-de-whatsapp-en-un-juicio-laboral/
- STS 4544/2024: https://fraternidad.com/sites/default/files/area-legal/jurisdiccion/STS_4544_2024.pdf
- Review speed 40–80 pages/h: https://enterprisedna.co/resources/insights/law-discovery-redaction-cost
- Thomson Reuters CoCounsel (55 % reduction, vendor claim): https://legal.thomsonreuters.com/blog/how-cocounsel-legal-gives-litigators-back-6-weeks-a-year/
- Wolters Kluwer Future Ready Lawyer 2026: https://www.wolterskluwer.com/es-es/expert-insights/adopcion-ia-legal-ahorro-tiempo-crecimiento-ingresos
