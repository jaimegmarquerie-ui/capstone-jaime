# Capstone Round 1 · Verifiable AI for a small employment-law firm

**Client (fictitious):** Chleo, managing partner of *Lexora Laboral Abogados*, a 6-person employment-law firm in Madrid. She is afraid AI is a black box.

**Pitch in one line:** *the AI reads and proposes, code calculates and checks, the lawyer reviews only what is flagged, and every step is traced in LangSmith.*

> All firm data in this repository is **synthetic**. Public figures come with their sources. No real client or personal data.

## Repository structure
```
capstone-jaime/
├── data/                 public figures (raw/) + synthetic firm data (synthetic/), see data/README.md
├── research/
│   ├── sector_research.md
│   ├── opportunities_risks.md
│   └── use_cases.md
├── dashboard/
│   ├── dashboard.pbix
│   └── dashboard_documentation.md
├── n8n/
│   ├── workflow.json
│   ├── triage_code_node.js
│   └── workflow_documentation.md
├── langsmith/
│   ├── extract_and_verify.py   AI extraction + deterministic checks, traced
│   ├── verify.py               the checks (no AI)
│   ├── sample_cases/           3 fictitious case files
│   ├── expected.json           hand-labelled answers
│   └── langsmith_notes.md
├── cost_estimation/
│   ├── cost_analysis.md
│   └── timeline_estimate.md
├── feedback/round1_decision.md
├── scripts/generate_synthetic_data.py
├── requirements.txt
└── .env.example
```

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                  # then fill in your own keys (never commit .env)
```

## How to view or run each piece
| Piece | How |
|---|---|
| Synthetic data | `python scripts/generate_synthetic_data.py` |
| Dashboard | Open `dashboard/dashboard.pbix` in Power BI Desktop (screenshot in `dashboard/`) |
| n8n POC | Import `n8n/workflow.json` into n8n, add a Gemini credential, run with one inquiry |
| LangSmith sample | `python langsmith/extract_and_verify.py` (offline test: `--mock`). Traces in the LangSmith project `capstone-round1` |

## Round 1 checklist
- [x] Research pack (`research/`)
- [ ] Dashboard + documentation
- [ ] n8n POC + documentation
- [ ] LangSmith sample evidence (link or screenshots in `langsmith/langsmith_notes.md`)
- [x] Cost and timeline (`cost_estimation/`)
- [ ] `feedback/round1_decision.md` (after the instructor's feedback)
