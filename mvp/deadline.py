"""Deadline to challenge a dismissal: 20 business days (art. 59.3 Estatuto de los Trabajadores).

The holiday list is read from n8n/triage_code_node.js, so the n8n flow and the MVP always use the
same calendar (one source of truth). Weekends and those national holidays are not business days;
August counts for dismissals. Regional/local holidays and the suspension caused by filing the
conciliation request (SMAC) are NOT modelled: shown as a limitation in the app.
"""

from __future__ import annotations

import re
from datetime import date, timedelta
from pathlib import Path

import numpy as np

N8N_CODE = Path(__file__).resolve().parent.parent / "n8n" / "triage_code_node.js"
BUSINESS_DAYS = 20
URGENT_BELOW = 5


def load_holidays() -> list[str]:
    text = N8N_CODE.read_text(encoding="utf-8")
    block = re.search(r"HOLIDAYS\s*=\s*new Set\(\[(.*?)\]\)", text, re.DOTALL)
    return sorted(set(re.findall(r"\d{4}-\d{2}-\d{2}", block.group(1)))) if block else []


HOLIDAYS = load_holidays()
CALENDAR_END = date.fromisoformat(HOLIDAYS[-1][:4] + "-12-31") if HOLIDAYS else date(2026, 12, 31)


def filing_deadline(dismissal: date) -> date:
    """20th business day counted from the day after the dismissal takes effect."""
    return np.busday_offset(dismissal.isoformat(), BUSINESS_DAYS, roll="forward", holidays=HOLIDAYS).astype(object)


def business_days_left(arrival: date, deadline: date) -> int:
    """Business days after the arrival date up to and including the deadline (negative if expired)."""
    if deadline >= arrival:
        return int(np.busday_count((arrival + timedelta(days=1)).isoformat(), (deadline + timedelta(days=1)).isoformat(), holidays=HOLIDAYS))
    return -int(np.busday_count((deadline + timedelta(days=1)).isoformat(), (arrival + timedelta(days=1)).isoformat(), holidays=HOLIDAYS))


def deadline_status(dismissal: date | None, arrival: date) -> dict:
    """Return {'state', 'level', 'deadline', 'days_left', 'message', 'warnings'}."""
    warnings = []
    if dismissal is None:
        return {"state": "URGENTE", "level": "red", "deadline": None, "days_left": None,
                "message": "URGENTE: falta la fecha del despido. Pídesela al cliente hoy.", "warnings": warnings}
    deadline = filing_deadline(dismissal)
    if arrival < dismissal:
        warnings.append(f"El despido aún no ha surtido efecto; el plazo empieza a contar el {fmt_date(dismissal + timedelta(days=1))}.")
    if max(deadline, arrival) > CALENDAR_END:
        warnings.append(f"Calendario de festivos solo hasta el {fmt_date(CALENDAR_END)}: revisa el plazo con el calendario del juzgado.")
    left = business_days_left(arrival, deadline)
    if deadline == arrival:
        state, level = "VENCE HOY", "red"
    elif deadline < arrival:
        state, level = "PLAZO VENCIDO", "black"
    elif left < URGENT_BELOW:
        state, level = "URGENTE", "red"
    else:
        state, level = "Plazo normal", "green"
    days_txt = {"VENCE HOY": "vence hoy", "PLAZO VENCIDO": f"venció hace {abs(left)} días hábiles"}.get(
        state, f"quedan {left} días hábiles")
    return {"state": state, "level": level, "deadline": deadline, "days_left": left,
            "message": f"{state}: fecha límite para presentar la papeleta/demanda {fmt_date(deadline)} ({days_txt}).",
            "warnings": warnings}


def fmt_date(d: date) -> str:
    return d.strftime("%d/%m/%Y")
