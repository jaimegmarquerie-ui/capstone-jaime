# Use case proposals for a small employment-law firm

All three use cases follow the same rule: **the AI reads, code checks, the lawyer decides.** They fit a 6-person firm because they need no IT team, run on hosted tools and save the most expensive resource: lawyer hours.

## Use case 1 · Verified case file (main use case → MVP in Round 2)
| | |
|---|---|
| Problem | A typical dismissal file has 15–25 documents and 60–90 pages (dismissal letter, contract, 12 payslips, employment history, collective agreement, emails). A lawyer spends 2.3–2.9 h (central value 2.6 h) reading and cross-checking it to build the case file. See `case_file_volume_and_time.md` |
| Input | The client's documents (PDF/text) |
| AI does | Extracts key facts (dates, salary, seniority, category, reason given) **with the literal quote and page for each one** |
| Code does | Checks every quote exists in the document; compares documents (salary in payslip vs. contract; dismissal date in letter vs. employment history); flags empty mandatory fields |
| Lawyer does | Reviews only the red items, then approves the case file |
| Output | A one-page case file: green = verified with a link to the page, red = needs review, with the reason |
| Success metric | Preparation time from 2.6 h to 0.75 h per case (central; range 0.5–1.0 h); 0 unverified quotes accepted |
| Fit for size | Highest value per hour saved; no integration needed for a first version |

## Use case 2 · Deadlines and severance estimate
| | |
|---|---|
| Problem | Missing the 20-business-day deadline to challenge a dismissal loses the case; manual counting of business days is error-prone |
| Input | Dates and salary extracted in use case 1 |
| AI does | Nothing: it only supplies the inputs from use case 1 |
| Code does | Calculates the filing deadline (business days, court calendar) and an indicative severance (e.g. 33 days of salary per year worked, capped by law); lists cases with fewer than 5 business days left |
| Lawyer does | Confirms the dates and the legal basis before advising the client |
| Success metric | 0 missed deadlines; urgent cases visible the same day they arrive |
| Fit for size | Cheap to build once the extraction exists; protects the firm from its worst risk |

## Use case 3 · Inquiry triage (n8n proof of concept in Round 1)
| | |
|---|---|
| Problem | Inquiries arrive by web form, email and WhatsApp; urgent dismissals sit in the inbox next to price questions |
| Input | One inquiry (text + received date) |
| AI does | Classifies it (dismissal, wage claim, working conditions, other) and extracts the dismissal date if mentioned |
| Code does | Computes urgency from the dates (business days left); picks the list of documents to request |
| Lawyer does | Approves or edits the draft reply before it is sent |
| Output | Category + urgency + document checklist + draft reply |
| Success metric | ≥ 90 % correct category on the 40 synthetic inquiries; urgent cases flagged the same day |
| Fit for size | Replaces a receptionist task the firm does not have staff for |

## Why use case 1 for the MVP
It solves the biggest time loss, it is the clearest answer to Chleo's fear (every fact can be checked against its source) and use cases 2 and 3 reuse its output.
