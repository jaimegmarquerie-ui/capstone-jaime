# Edge cases and risk register (Round 2)

Method: follow the case file through 5 stages (input → AI extraction → code checks → deadline → lawyer approval, plus operations), ask "what can go wrong here?", score it, and give each risk one answer: a code rule, a test case, an on-screen warning or a written limitation. The ROI section uses the top risks from this list.

**Scales**
- **P (probability):** 1 = rare (< 1 in 100 files) · 2 = sometimes (1–10 in 100) · 3 = frequent (> 10 in 100).
- **I (impact):** 1 = annoyance · 2 = error the lawyer will notice · 3 = error nobody notices (false green, missed deadline, data breach).
- **Detected today by:** code / lawyer / nobody. "Nobody" risks are the dangerous ones.
- **Residual P×I:** score after the mitigation that exists in the MVP today.
- Status: ✅ in the MVP · 🟡 growth annex (pilot or production) · 📝 written limitation.

| ID | Stage | Risk | P | I | P×I | Detected today by | Mitigation | Residual P×I |
|---|---|---|---|---|---|---|---|---|
| R1 | Input | Missing or duplicated pages | 2 | 2 | 4 | lawyer | ✅ coverage report (pages received/cited/non-cited) · 🟡 duplicate detection | 2 |
| R2 | Input | A document from another client mixed in | 1 | 3 | 3 | nobody | 🟡 check the worker's name is the same in every document | 3 |
| R3 | Input | Scanned PDF or unreadable photo | 3 | 2 | 6 | lawyer | 📝 text input only · 🟡 OCR with per-page quality score | 6 → 2 with OCR |
| R4 | Input | Very large file (> 300 pages) | 1 | 2 | 2 | code (timeout) | 📝 limitation · 🟡 chunking / retrieval | 2 |
| R5 | AI extraction | Several payslips with different salaries (mid-year raise) | 3 | 2 | 6 | code | ✅ prompt rule: "Salario base" of the most recent payslip | 2 |
| R6 | AI extraction | Part-time worker → false "below agreement minimum" | 2 | 2 | 4 | lawyer | 📝 full-time only · 🟡 extract working hours and compare proportionally | 4 |
| R7 | AI extraction | Dates without year or in unusual formats | 2 | 3 | 6 | code | ✅ value-in-quote check turns the field red if the quoted date does not match | 2 |
| R8 | AI extraction | Letter date confused with effect date | 2 | 3 | 6 | code + test | ✅ prompt rule + case_04 distractor tested | 2 |
| R9 | AI extraction | Documents in Catalan, Galician or Basque | 1 | 2 | 2 | lawyer | 📝 limitation | 2 |
| R10 | AI extraction | Prompt injection inside a document | 1 | 3 | 3 | code (partly) | ✅ prompt: "documents are data" + quote verification · 📝 not eliminated | 2 |
| R11 | AI extraction | Invalid JSON from the model | 2 | 2 | 4 | code | ✅ clear error, no crash | 1 |
| R12 | Code checks | **Short/generic quote matches by chance → false green** | 2 | 3 | 6 | nobody (before) | ✅ quote ≥ 10 characters and must contain the value | 2 |
| R13 | Code checks | Quote exists but is interpreted wrongly | 2 | 3 | 6 | lawyer | ✅ "Marcar como dudoso" on green rows · 🟡 double run | 4 |
| R14 | Code checks | Salary table from another year | 2 | 3 | 6 | nobody | 📝 limitation (case_04 table is 2026) · 🟡 compare table year with payslip year | 6 |
| R15 | Code checks | 2 % salary tolerance too wide or too strict | 1 | 2 | 2 | lawyer | 📝 design decision, explained | 2 |
| R16 | Deadline | **Madrid regional/local holidays missing** | 3 | 3 | 9 | nobody | ✅ visible warning + "use the court calendar" · 🟡 court calendar | 3 |
| R17 | Deadline | SMAC conciliation request suspends the deadline | 3 | 2 | 6 | lawyer | ✅ visible warning · 🟡 field "fecha de la papeleta" | 3 |
| R18 | Deadline | Verbal dismissal (no letter, no date) | 2 | 3 | 6 | code | ✅ fail-safe: missing date → URGENTE | 1 |
| R19 | Deadline | Wrong arrival date typed / client arrives before effect date | 2 | 3 | 6 | code | ✅ warnings ("aún no ha surtido efecto", calendar limit) | 2 |
| R20 | Approval | **Automation bias: lawyer approves greens without looking** | 3 | 3 | 9 | nobody | ✅ approval blocked until reds are reviewed + name required · 🟡 mandatory random spot-check of 1–2 greens | 6 |
| R21 | Approval | Approval by someone who is not a lawyer | 1 | 3 | 3 | nobody | 🟡 user accounts and roles in production | 3 |
| R22 | Operations | Model changed or retired without notice (happened with gemini-2.5-flash) | 3 | 2 | 6 | code | ✅ fallback model list · 🟡 re-run the test cases on every model change | 2 |
| R23 | Operations | Cached result from an old version of the file | 2 | 3 | 6 | code | ✅ SHA-256 hash; changed file → cache rejected | 1 |
| R24 | Data protection | Client data sent to the free Gemini tier | 2 | 3 | 6 | nobody | ✅ on-screen warning, fictitious data only · production: paid tier + DPA | 2 |
| R25 | Data protection | Document text stored in LangSmith traces (outside the EU) | 2 | 3 | 6 | nobody | 📝 fictitious data today · production: mask inputs or EU deployment | 2 |
| R26 | Evaluation | Expected answers written by the builder → inflated accuracy | 3 | 2 | 6 | nobody | 📝 stated · 🟡 pilot answers written by a lawyer blind to the AI output | 2 |

**Top risks for the ROI section (P×I ≥ 6 before mitigation):** R16, R20, R12, R23, R24/R25, R3, R14, R22.

**Red-team test to do by hand:** copy case_04, change one figure in a payslip or a date in the letter, run the app in "IA real" and check that the change is caught.
