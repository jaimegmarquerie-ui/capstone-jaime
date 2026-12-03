"""Generate the SYNTHETIC datasets for the capstone (Round 1).

Everything produced here is invented. No real firm, client or person.
Assumptions are documented in data/README.md.

Usage:
    python scripts/generate_synthetic_data.py
Outputs:
    data/synthetic/cases.csv       one row per new case at the fictitious firm (12 months)
    data/synthetic/inquiries.csv   incoming client inquiries (input for the n8n POC)
"""

from __future__ import annotations

import random
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
rng = np.random.default_rng(SEED)
random.seed(SEED)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "synthetic"
OUT.mkdir(parents=True, exist_ok=True)

# Simplified procedural calendar: weekends + national holidays + 24 and 31 December (art. 182 LOPJ).
# Regional/local holidays of the court's seat are NOT included. August counts as business days for dismissals.
HOLIDAYS = np.array(
    [
        "2025-12-06", "2025-12-08", "2025-12-24", "2025-12-25", "2025-12-31",
        "2026-01-01", "2026-01-06", "2026-04-03", "2026-05-01",
        "2026-08-15", "2026-10-12", "2026-11-02", "2026-12-07",
        "2026-12-08", "2026-12-24", "2026-12-25", "2026-12-31",
    ],
    dtype="datetime64[D]",
)

LAWYERS = ["Lawyer A (partner)", "Lawyer B", "Lawyer C"]
CASE_TYPES = {
    "Dismissal (despido)": 0.55,
    "Wage claim (reclamación de cantidad)": 0.25,
    "Change of working conditions": 0.10,
    "Other employment matters": 0.10,
}


def business_days_between(start: date, end: date) -> int:
    """Business days after `start` up to and including `end` (same rule as the n8n code node)."""
    return int(np.busday_count(start + timedelta(days=1), end + timedelta(days=1), holidays=HOLIDAYS))


def add_business_days(start: date, n: int) -> date:
    """The day of `start` is not counted; counting begins on the next business day."""
    return pd.Timestamp(np.busday_offset(start, n, roll="backward", holidays=HOLIDAYS)).date()


def make_cases() -> pd.DataFrame:
    start, end = date(2025, 12, 1), date(2026, 11, 30)
    days = (end - start).days
    rows = []
    n_cases = 252  # ~21 new cases per month (assumption A1 in data/README.md)
    types = list(CASE_TYPES)
    weights = list(CASE_TYPES.values())
    for i in range(1, n_cases + 1):
        intake = start + timedelta(days=int(rng.integers(0, days + 1)))
        while intake.weekday() >= 5:  # firm opens Mon-Fri
            intake += timedelta(days=1)
        case_type = random.choices(types, weights)[0]
        pages = int(np.clip(rng.normal(75, 30), 15, 180))  # typical dismissal file 60-90 pages (research/case_file_volume_and_time.md)
        # Manual preparation (assumption A2): reading at ~40 pages/h + ~0.7 h of cross-checks
        prep_manual = round(float(np.clip(0.7 + pages / 40 + rng.normal(0, 0.4), 1.0, 6.5)), 2)
        dismissal_date = deadline = None
        bdays_left = None
        if case_type.startswith("Dismissal"):
            # Client arrives 1-19 business days after the dismissal (assumption A3)
            delay = int(rng.integers(1, 20))
            dismissal_date = pd.Timestamp(np.busday_offset(intake, -delay, roll="backward", holidays=HOLIDAYS)).date()
            deadline = add_business_days(dismissal_date, 20)  # 20 business days to file (art. 59.3 ET)
            bdays_left = business_days_between(intake, deadline)
        inconsistency = bool(rng.random() < 0.12)  # assumption A4
        billable = round(float(np.clip(rng.normal(9, 3), 3, 20)), 1)
        rows.append(
            {
                "case_id": f"C-{i:04d}",
                "intake_date": intake.isoformat(),
                "intake_month": intake.strftime("%Y-%m"),
                "case_type": case_type,
                "lawyer": random.choice(LAWYERS),
                "document_pages": pages,
                "prep_hours_manual": prep_manual,
                "dismissal_date": dismissal_date.isoformat() if dismissal_date else "",
                "filing_deadline": deadline.isoformat() if deadline else "",
                "business_days_left_at_intake": bdays_left if bdays_left is not None else "",
                "urgent_lt5_business_days": bool(bdays_left is not None and bdays_left < 5),
                "late_inconsistency_found": inconsistency,
                "billable_hours": billable,
                "synthetic": True,
            }
        )
    return pd.DataFrame(rows).sort_values("intake_date").reset_index(drop=True)


INQUIRY_TEMPLATES = {
    "dismissal": [
        "Hola, me despidieron el {d} por causas objetivas y no estoy de acuerdo. ¿Qué puedo hacer?",
        "Buenas, el {d} me entregaron una carta de despido disciplinario. Llevo {y} años en la empresa.",
        "Me han echado del trabajo el {d} sin explicación. ¿Tengo derecho a indemnización?",
    ],
    "wage_claim": [
        "La empresa me debe las dos últimas nóminas y la paga extra. ¿Cómo lo reclamo?",
        "No me han pagado las horas extra de los últimos meses. Trabajo en hostelería.",
        "Me deben el finiquito desde que terminé el contrato. ¿Qué plazo tengo?",
    ],
    "working_conditions": [
        "Me han cambiado el horario de mañana a noche sin preguntarme. ¿Es legal?",
        "Quieren trasladarme a otra ciudad a 200 km. ¿Puedo negarme?",
    ],
    "other": [
        "¿Me podéis decir cuánto cobráis por una consulta?",
        "Quería información sobre una baja por maternidad y mis derechos.",
        "Tengo una duda sobre mi contrato de prácticas.",
    ],
}


def make_inquiries(n: int = 40) -> pd.DataFrame:
    rows = []
    base = date(2026, 11, 2)
    cats = list(INQUIRY_TEMPLATES)
    weights = [0.5, 0.25, 0.1, 0.15]
    for i in range(1, n + 1):
        received = base + timedelta(days=int(rng.integers(0, 26)))
        cat = random.choices(cats, weights)[0]
        text = random.choice(INQUIRY_TEMPLATES[cat])
        dismissal = ""
        if cat == "dismissal":
            d = pd.Timestamp(np.busday_offset(received, -int(rng.integers(1, 17)), roll="backward", holidays=HOLIDAYS)).date()
            dismissal = d.isoformat()
            text = text.format(d=d.strftime("%d/%m/%Y"), y=int(rng.integers(1, 15)))
        rows.append(
            {
                "inquiry_id": f"Q-{i:03d}",
                "received_date": received.isoformat(),
                "channel": random.choice(["web form", "email", "WhatsApp"]),
                "text": text,
                "expected_category": cat,  # ground truth for checking the POC
                "dismissal_date_in_text": dismissal,
                "synthetic": True,
            }
        )
    return pd.DataFrame(rows).sort_values("received_date").reset_index(drop=True)


if __name__ == "__main__":
    cases = make_cases()
    inquiries = make_inquiries()
    cases.to_csv(OUT / "cases.csv", index=False)
    inquiries.to_csv(OUT / "inquiries.csv", index=False)
    print(f"cases.csv: {len(cases)} rows | inquiries.csv: {len(inquiries)} rows -> {OUT}")
