"""Deterministic checks for an AI-extracted case file.

No LLM here: these rules decide what is green (verified) and what is red (lawyer must review).
The LLM only proposes; this module checks.
"""

from __future__ import annotations

import re
import unicodedata
from datetime import date

MANDATORY_FIELDS = ["dismissal_date", "start_date", "annual_salary_contract", "monthly_salary_payslip", "category"]
SALARY_TOLERANCE = 0.02  # 2 % difference allowed between contract and payslip


def split_pages(text: str) -> dict[int, str]:
    """Split a document marked with [PAGE n] into {n: page_text}."""
    pages: dict[int, str] = {}
    parts = re.split(r"\[PAGE (\d+)\]", text)
    for i in range(1, len(parts), 2):
        pages[int(parts[i])] = parts[i + 1]
    return pages


def _normalise(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).lower()
    return re.sub(r"\s+", " ", s).strip()


def quote_exists(quote: str, page: int, pages: dict[int, str]) -> bool:
    if not quote or page not in pages:
        return False
    return _normalise(quote) in _normalise(pages[page])


def _to_date(value) -> date | None:
    try:
        return date.fromisoformat(str(value))
    except (TypeError, ValueError):
        return None


def verify(extraction: dict, document_text: str) -> dict:
    """Return {'fields': {name: {...status, reason}}, 'flags': [...], 'n_red': int}."""
    pages = split_pages(document_text)
    fields_out: dict[str, dict] = {}
    flags: list[str] = []
    fields = extraction.get("fields", {})

    # 1. Every mandatory field must exist, and its quote must be found on the page it claims
    for name in MANDATORY_FIELDS:
        item = fields.get(name) or {}
        value, quote, page = item.get("value"), item.get("quote", ""), item.get("page")
        if value in (None, "", "null"):
            fields_out[name] = {"value": None, "status": "red", "reason": "missing: not found in the documents"}
            flags.append(f"missing_{'payslip' if name == 'monthly_salary_payslip' else name}")
            continue
        try:
            page = int(page)
        except (TypeError, ValueError):
            page = -1
        if quote_exists(quote, page, pages):
            fields_out[name] = {"value": value, "quote": quote, "page": page, "status": "green", "reason": "quote found on the page"}
        else:
            fields_out[name] = {"value": value, "quote": quote, "page": page, "status": "red", "reason": "quote NOT found: possible invention"}
            flags.append(f"unverified_{name}")

    # 2. Cross-document check: contract salary vs payslip salary
    payments = (fields.get("payments_per_year") or {}).get("value") or 14
    annual = (fields.get("annual_salary_contract") or {}).get("value")
    monthly = (fields.get("monthly_salary_payslip") or {}).get("value")
    try:
        expected_monthly = float(annual) / float(payments)
        if monthly not in (None, "") and abs(float(monthly) - expected_monthly) / expected_monthly > SALARY_TOLERANCE:
            flags.append("salary_mismatch")
            fields_out["monthly_salary_payslip"]["status"] = "red"
            fields_out["monthly_salary_payslip"]["reason"] = (
                f"payslip {float(monthly):.2f} € ≠ contract {expected_monthly:.2f} € ({annual} / {payments} payments)"
            )
    except (TypeError, ValueError, ZeroDivisionError):
        pass

    # 3. Date sanity: dismissal after start
    d_dis = _to_date((fields.get("dismissal_date") or {}).get("value"))
    d_start = _to_date((fields.get("start_date") or {}).get("value"))
    if d_dis and d_start and d_dis <= d_start:
        flags.append("dismissal_before_start")
        fields_out["dismissal_date"]["status"] = "red"
        fields_out["dismissal_date"]["reason"] = "dismissal date is not after the start date"

    n_red = sum(1 for f in fields_out.values() if f["status"] == "red")
    return {"fields": fields_out, "flags": sorted(set(flags)), "n_red": n_red, "n_green": len(fields_out) - n_red}
