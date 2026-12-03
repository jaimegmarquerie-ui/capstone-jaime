# GDPR documentation (Round 2)

**Scope:** the verified case file (MVP) and the inquiry triage workflow at *Lexora Laboral* (fictitious). Applicable law: GDPR (Regulation (EU) 2016/679) and the Spanish LOPDGDD (Organic Law 3/2018), plus lawyers' professional secrecy.
**Today:** the repository uses **only fictitious and synthetic data**. This document describes what a real deployment needs.

> Consultant's assessment for a fictitious case; the firm's data protection adviser must review it before go-live.

## 1. Roles
| Party | GDPR role | Agreement needed |
|---|---|---|
| Lexora Laboral | **Controller** (decides why and how client data is processed) | — |
| Consultant (hosted service, support) | **Processor**: the service runs on servers he contracts in the EU, so he processes the client files on the firm's behalf | Data-processing agreement (art. 28) signed **before the first free file**, with confidentiality, sub-processor list and deletion on termination |
| Google (Gemini API, **paid tier**) | Processor | Google Cloud data-processing terms; no training on client data |
| LangSmith (traces) | Processor | DPA + transfer safeguards (EU–US Data Privacy Framework or SCCs), **or** masked inputs / EU deployment |
| n8n Cloud | Processor | DPA; EU hosting region |
| Hosting of the app | Processor | EU server; DPA |

## 2. Data processed
| Category | Examples | Notes |
|---|---|---|
| Client (worker) identification | Name, ID number, address | Needed to identify the file |
| Employment data | Contract, category, salary, payslips, employment history, dismissal letter | Core of the case |
| **Special categories (art. 9)** | Health data (sick leave), trade-union membership, data in harassment cases | May appear in documents |
| Third parties | Employer staff named in letters and emails | Data subjects who did not provide the data |
| Inquiries | Text and contact details of people who write to the firm | Some never become clients |

## 3. Lawful basis
- **Art. 6(1)(b), contract:** preparing the client's case is part of the legal service the client asked for.
- **Art. 6(1)(f), legitimate interest:** third parties' data in the documents and inquiries before a contract exists (balancing test recorded below).
- **Art. 9(2)(f), legal claims:** special-category data needed to establish, exercise or defend legal claims.
- **Balancing test (summary):** the firm's interest in defending its client and in answering inquiries is legitimate; the processing is expected in a law firm; the AI step does not create new uses; safeguards: minimisation, professional secrecy, short retention and no automated decisions.

## 4. Principles applied (art. 5)
| Principle | Measure |
|---|---|
| Purpose limitation | Data used only to prepare the case; **not** used to train models (paid tier) |
| Minimisation | Only the case documents are sent; the MVP extracts a fixed list of fields; in production, ID numbers can be masked before the AI step |
| Accuracy | Every extracted fact has a quote checked by code; the lawyer corrects and approves |
| Storage limitation | AI cache and traces deleted after 90 days (proposal); the client file follows the firm's legal retention policy |
| Integrity and confidentiality | EU hosting, encryption in transit and at rest, user accounts, no keys in code (`.env` excluded from Git) |
| Accountability | This document, the record of processing, DPAs, risk register, training log |

## 5. No automated decisions (art. 22)
The system makes **no decision with legal or similarly significant effects**: it proposes data; a lawyer reviews and approves. The deadline is calculated by code but checked by the lawyer, with a fail-safe (missing date → URGENT).

## 6. Data subjects' rights
Information: the engagement letter and the website privacy notice state that AI tools help prepare files, which providers are involved and that a lawyer reviews everything. Access, rectification, erasure, restriction and objection are handled by the firm's existing procedure; the AI cache and traces are included in searches and deletions.

## 7. International transfers
Prefer EU regions for every provider. If LangSmith or another US service is used with real data: Data Privacy Framework certification or SCCs, and preferably **masked inputs** (traces without document text).

## 8. Data protection impact assessment (art. 35)
**Recommendation: do a DPIA before the pilot with real files.** Reasons: new technology (AI), special-category data, and data of vulnerable people (dismissed workers). The Spanish AEPD lists the combination of these criteria as a sign that a DPIA is needed. The risk register (`research/edge_cases_risk_register.md`, R24–R25) is the starting point.

## 9. Security measures
Paid AI tier with DPA; EU hosting; user accounts with roles (only lawyers approve); access log; masked traces; backups; deletion of the AI cache after 90 days; incident procedure (notify the AEPD within 72 h if required, art. 33); staff training (also counts for AI literacy).

## 10. Hosted service: what changes (pricing decision of 3 Dec 2026)
The verified case file is offered as a service hosted by the consultant (EU servers), not installed at each firm. Consequences: the consultant is the processor for every firm and Google, LangSmith and the server provider become his **sub-processors** (listed in each DPA, firm informed of changes); the paid AI tier is contracted by the consultant, with its data-processing terms; each firm's data is kept separate; firms can export and delete their data at any time; the DPA is signed **before** the first free file, because that file already contains real personal data; liability insurance covers data incidents.

## 11. Pilot with real data: checklist before starting
- [ ] DPAs signed with every processor
- [ ] Paid AI tier with data-processing terms on the hosted service (never the free tier)
- [ ] LangSmith inputs masked or EU deployment
- [ ] DPIA completed and signed
- [ ] Privacy notice and engagement letter updated
- [ ] Anonymised past files for testing (names and IDs replaced)
- [ ] Staff trained
