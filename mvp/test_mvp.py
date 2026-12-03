"""Acceptance tests for the MVP. Mock mode only: no AI calls, no keys needed.

Run from the repo root:  python mvp/test_mvp.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core  # noqa: E402
from deadline import deadline_status, filing_deadline  # noqa: E402
from extra_checks import parse_es_number, quote_quality, value_in_quote  # noqa: E402

cache_before = sorted(core.CACHE_DIR.glob("*.json")) if core.CACHE_DIR.exists() else []
results = []


def check(name: str, condition: bool) -> None:
    results.append((name, condition))
    print(("PASS " if condition else "FAIL ") + name)


def ev(case_id: str) -> dict:
    return core.evaluate(core.run_mock(case_id))


# 1. The three Round 1 cases give the same result as this morning
e1, e2, e3, e4 = ev("case_01"), ev("case_02"), ev("case_03"), ev("case_04")
check("case_01: 5 green, 0 red, no flags", (e1["n_green"], e1["n_red"], e1["flags"]) == (5, 0, []))
check("case_02: 4 green, 1 red, salary_mismatch", (e2["n_green"], e2["n_red"]) == (4, 1) and "salary_mismatch" in e2["flags"])
check("case_03: 3 green, 2 red, missing date + payslip",
      (e3["n_green"], e3["n_red"]) == (3, 2) and {"missing_dismissal_date", "missing_payslip"} <= set(e3["flags"]))
check("case_03: deadline fail-safe URGENTE", core.deadline_for(e3, date(2026, 12, 4))["state"] == "URGENTE"
      and core.deadline_for(e3, date(2026, 12, 4))["deadline"] is None)

# 2. case_04: two traps, everything else green
reds = {r["field"] for r in e4["rows"] if r["status"] == "red"}
check("case_04: salary_mismatch + below_agreement_minimum", {"salary_mismatch", "below_agreement_minimum"} <= set(e4["flags"]))
check("case_04: exactly the two trap fields are red", reds == {"monthly_salary_payslip", "agreement_min_annual_salary"})
check("case_04: dismissal date = effect date 2026-11-11 (not letter date)", e4["dismissal_date"] == date(2026, 11, 11))
minimum_row = next(r for r in e4["rows"] if r["field"] == "agreement_min_annual_salary")
check("case_04: salary difference 700 € shown", "Diferencia anual: 700 €" in minimum_row["reason"])
check("case_04: coverage 28 pages, non-cited pages listed",
      e4["coverage"]["total"] == 28 and 10 in e4["coverage"]["not_cited"] and "7–18" in e4["coverage"]["not_cited_txt"])

# 3. Deadlines
check("case_01 deadline = 2026-12-01", filing_deadline(date(2026, 11, 3)) == date(2026, 12, 1))
check("case_04 deadline = 2026-12-11", filing_deadline(date(2026, 11, 11)) == date(2026, 12, 11))
s = deadline_status(date(2026, 11, 11), date(2026, 12, 4))
check("case_04 arrival 04/12: 3 days left, URGENTE", (s["days_left"], s["state"]) == (3, "URGENTE"))
check("arrival = deadline: VENCE HOY", deadline_status(date(2026, 11, 11), date(2026, 12, 11))["state"] == "VENCE HOY")
check("arrival after deadline: PLAZO VENCIDO", deadline_status(date(2026, 11, 11), date(2026, 12, 14))["state"] == "PLAZO VENCIDO")
check("plenty of time: Plazo normal", deadline_status(date(2026, 11, 11), date(2026, 11, 12))["state"] == "Plazo normal")
w = deadline_status(date(2026, 11, 11), date(2026, 11, 5))["warnings"]
check("arrival before effect: 'aún no ha surtido efecto' warning", any("aún no ha surtido efecto" in x for x in w))
check("dates after 2026: calendar warning", any("Calendario" in x for x in deadline_status(date(2026, 12, 20), date(2026, 12, 21))["warnings"]))

# 4. Anti false-green and number parsing
f = {"payments": {"status": "green", "value": 14, "quote": "14 pagas"},
     "annual_salary_contract": {"status": "green", "value": 28000, "quote": "Salario bruto anual: 21.000 euros"}}
quote_quality(f)
check("short quote '14 pagas' turns red", f["payments"]["status"] == "red")
check("quote that does not contain the value turns red", f["annual_salary_contract"]["status"] == "red")
check("Spanish number parsing", (parse_es_number("21.000,50"), parse_es_number("22.400"), parse_es_number(1540)) == (21000.5, 22400.0, 1540.0))
check("Spanish date inside quote", value_in_quote("start_date", "2022-02-14", "inicio: 14 de febrero de 2022"))

# 5. Cache honesty and freshness
try:
    core.save_cache(core.run_mock("case_01"))
    check("mock results cannot be cached", False)
except ValueError:
    check("mock results cannot be cached", True)
cache_after = sorted(core.CACHE_DIR.glob("*.json")) if core.CACHE_DIR.exists() else []
check("tests created no cached result", cache_before == cache_after)
fake = {"case_id": "case_04", "case_hash": "different"}
check("changed file -> cache would be rejected (hash differs)", fake["case_hash"] != core.case_hash("case_04"))

# 6. The Round 1 script still prints the same for case_01-03
repo = Path(__file__).resolve().parent.parent
out = subprocess.run([sys.executable, str(repo / "langsmith" / "extract_and_verify.py"), "--mock"],
                     capture_output=True, text=True, encoding="utf-8", cwd=repo,
                     env={**os.environ, "PYTHONIOENCODING": "utf-8"}).stdout  # Windows pipes default to cp1252
check("extract_and_verify.py --mock: case_01-03 unchanged",
      "=== case_01 · green 5 · red 0" in out and "=== case_02 · green 4 · red 1 · flags ['salary_mismatch']" in out
      and "=== case_03 · green 3 · red 2" in out)

failed = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} tests passed")
sys.exit(1 if failed else 0)
