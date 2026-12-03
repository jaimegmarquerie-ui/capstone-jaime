# Sector research: small employment-law firms in Spain

**Sector:** legal services · **Company size:** small (6 people) · **Client:** Chleo, managing partner of *Lexora Laboral* (fictitious)

## 1. The company (fictitious profile)
| | |
|---|---|
| Name | Lexora Laboral Abogados (invented for this project) |
| Location | Madrid |
| Team | Chleo (managing partner), 2 associate lawyers, 1 paralegal, 1 office administrator, 1 part-time trainee |
| Practice | Employment law for workers and small employers: dismissals, wage claims, changes of working conditions |
| Volume (assumption) | ~21 new cases per month |
| Current tools | Email, WhatsApp, shared drive, Word, a basic case-management tool. Some lawyers use ChatGPT on personal accounts |
| Chleo's position | Afraid AI is a black box she cannot trust or explain to clients |

## 2. Market context (real, public figures)
- **Size:** the Spanish legal services sector billed **€14,193 million in 2023**, more than 30 % above 2018 (CGAE).
- **Small firms matter:** firms with **fewer than 10 people** (including solo practitioners) generated **half of the sector's revenue in 2023** (Abogacía Española).
- **Demand in employment law:** the Social (employment) jurisdiction received **115,342 new cases in Q3 2025**, +1.2 % year on year, while total new cases across all jurisdictions fell 12.5 % (CGPJ).
- **Price of a lawyer's hour:** an employment lawyer charges roughly **€90–200 per hour** (fee guides, 2026). Every hour of non-billable work has a real opportunity cost.

## 3. The problem we found
0. **Case files are large.** A typical dismissal file has 15–25 documents and 60–90 pages; complex ones exceed 150 pages (see `case_file_volume_and_time.md`).
1. **Too much time is not billable.** In a 2025 survey of 633 small-firm lawyers, **41.9 % said less than half of their time is billable** (Wolters Kluwer). Reading and organising client documents at the start of a case is a typical non-billable task.
2. **Tight legal deadlines.** A worker has **20 business days** to challenge a dismissal (art. 59.3 Estatuto de los Trabajadores). Clients often arrive late, so the firm must extract dates and key facts fast and without mistakes.
3. **Lawyers already use AI, but unsafely.** **88 %** of solo lawyers and small firms in Spain already use AI (vLex, 2026), mostly general chatbots. This creates two risks:
   - **Invented citations:** Spanish courts have already sanctioned lawyers for AI-invented case law: a formal warning from the Constitutional Court (19 fake citations, 2024), fines of €420 and €840 from TSJ Canarias and €1,800 from TSJ Galicia (2026).
   - **Professional secrecy and GDPR:** pasting a client's contract or emails into an open chatbot can breach professional secrecy and data-protection rules (Economist & Jurist; ICAM guide on responsible AI use).
4. **Regulators now expect control.** The General Council of Spanish Lawyers (CGAE) approved **Circular 3/2026 on generative AI and the duty to verify** (April 2026), and the Madrid Bar's guide asks firms to ensure **traceability and to document how AI is used**.

**In one sentence:** small employment-law firms lose billable hours on document work under tight deadlines, and the AI they already use is not verifiable, not confidential and not traceable.

## 4. Why a small firm (fit for company size)
- No IT team: the solution must be simple, hosted and low-maintenance.
- Small budget but high-value hours: saving 2–3 hours of a lawyer's time per case is worth more than the tool.
- One decision-maker (Chleo): short sales cycle if she trusts the system. Trust and transparency are the deciding factors.

## 5. Data sources used
| Data | Type | Use |
|---|---|---|
| CGPJ judicial statistics (press releases + datos.gob.es by judicial district) | Public | Market demand, dashboard |
| CGAE / Abogacía Española sector reports | Public | Market size |
| Wolters Kluwer small-firm survey 2025; vLex Legal Insights 2026 | Public | Problem evidence |
| Court sanctions for fake AI citations (TC, TSJ Canarias, TSJ Galicia) | Public | Risk evidence |
| `data/synthetic/cases.csv`, `inquiries.csv` | Synthetic (labelled) | The firm's internal workload, POC, LangSmith |

Not used: the CENDOJ case-law database. Its legal notice forbids commercial use and bulk downloads.

## Sources
- CGPJ, Q3 2025 court activity: https://www.poderjudicial.es/cgpj/es/Poder-Judicial/En-Portada/Los-organos-judiciales-de-toda-Espana-registraron-un-total-de-1-519-584-nuevos-asuntos-en-el-tercer-trimestre-de-2025--un-12-5---menos-que-hace-un-ano
- CGAE via Emprendedores (sector revenue 2023): https://emprendedores.es/noticias-de-empresa/la-abogacia-espanola-crece-pero-el-abogado-individual-sigue-sin-capturar-el-valor-el-problema-es-la-rentabilidad/
- Abogacía Española (revenue by firm size): https://www.abogacia.es/actualidad/noticias/el-sector-de-los-servicios-juridicos-se-consolida-y-ya-factura-un-21-mas-que-antes-de-la-pandemia/
- Wolters Kluwer, small law firm trends 2026: https://www.wolterskluwer.com/es-es/expert-insights/ai-trends-small-law-firms
- vLex, Legal Insights España 2026: https://vlex.es/spain-legal-insights-report-2026
- Sanctions: see `data/raw/ai_citation_sanctions_spain.csv`
- Economist & Jurist, professional secrecy and ChatGPT: https://www.economistjurist.es/noticias-juridicas/pegar-un-contrato-en-chatgpt-puede-poner-en-riesgo-el-secreto-profesional-del-abogado/
- ICAM guide on responsible AI: https://web.icam.es/el-icam-lanza-la-primera-guia-practica-para-un-uso-responsable-de-la-ia-en-la-abogacia/
- Employment lawyer fees: https://cuantomecuesta.com/es/abogado/
- CENDOJ legal notice: https://www.poderjudicial.es/sede/fr/Aide/Aviso-Legal
