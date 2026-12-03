"""MVP logic without any UI (the Streamlit app and the tests both use it).

Rules:
- The AI only proposes. The checks (verify.py + extra_checks.py) always run again on the AI
  extraction, also for cached results, so a cached result is never trusted blindly.
- Only REAL AI results are cached. Mock results are never written to mvp/cached_results/.
- Keys are never read into the UI: we only check whether the variables exist.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from datetime import date, datetime
from pathlib import Path

MVP_DIR = Path(__file__).resolve().parent
REPO = MVP_DIR.parent
LANGSMITH_DIR = REPO / "langsmith"
CASES_DIR = LANGSMITH_DIR / "sample_cases"
CACHE_DIR = MVP_DIR / "cached_results"
for p in (str(LANGSMITH_DIR), str(MVP_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

import extract_and_verify as eav  # noqa: E402
from deadline import deadline_status, fmt_date  # noqa: E402
from extra_checks import agreement_checks, fmt_eur, parse_es_number, quote_quality  # noqa: E402
from verify import split_pages, verify  # noqa: E402

FIELD_LABELS = {
    "dismissal_date": "Fecha de efectos del despido",
    "start_date": "Fecha de inicio de la relación laboral",
    "annual_salary_contract": "Salario bruto anual (contrato)",
    "monthly_salary_payslip": "Salario base mensual (última nómina)",
    "category": "Categoría profesional",
    "professional_group_level": "Grupo y nivel del convenio",
    "agreement_min_annual_salary": "Mínimo anual del convenio para ese grupo",
}
FLAG_LABELS = {
    "salary_mismatch": "La nómina no cuadra con el contrato",
    "below_agreement_minimum": "Salario por debajo del mínimo del convenio",
    "agreement_row_mismatch": "Fila del convenio que no corresponde al grupo",
    "dismissal_before_start": "Fecha de despido anterior al inicio",
}
GEMINI_VARS = ("LLM_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY")
FREE_TIER_NOTE = "Solo documentos ficticios: la capa gratuita de Gemini no es apta para datos de clientes."


class AnalysisError(Exception):
    """Friendly, key-free error message for the UI."""


# ---------- cases, keys ----------
def list_cases() -> list[str]:
    return sorted(p.stem for p in CASES_DIR.glob("case_*.txt"))


def read_case(case_id: str) -> str:
    return (CASES_DIR / f"{case_id}.txt").read_text(encoding="utf-8")


def case_hash(case_id: str) -> str:
    return hashlib.sha256(read_case(case_id).encode("utf-8")).hexdigest()


def key_status() -> dict:
    """Whether the variables exist. Values are never returned."""
    try:
        from dotenv import load_dotenv
        load_dotenv(REPO / ".env", override=False)
    except ImportError:
        pass
    return {"gemini": any(os.getenv(v) for v in GEMINI_VARS), "langsmith": bool(os.getenv("LANGSMITH_API_KEY"))}


# ---------- running the AI ----------
def run_mock(case_id: str) -> dict:
    """Offline simulation (no AI). Never cached."""
    out = eav.build_mock_pipeline(trace=False)(case_id)
    return {"case_id": case_id, "extraction": out["extraction"], "source": "mock",
            "model": None, "timestamp": None, "case_hash": case_hash(case_id)}


def _clean(msg: str) -> str:
    return re.sub(r"https?://\S+|key=\S+", "[oculto]", str(msg))


def run_real(case_id: str) -> dict:
    """Real Gemini call with LangSmith tracing. Raises AnalysisError with a Spanish message."""
    keys = key_status()
    if not keys["gemini"] or not keys["langsmith"]:
        missing = [n for n, ok in (("Gemini", keys["gemini"]), ("LangSmith", keys["langsmith"])) if not ok]
        raise AnalysisError(f"Falta la clave de {' y '.join(missing)} en el archivo .env. Usa 'Resultados guardados'.")
    try:
        out = eav.build_real_pipeline()(case_id)
    except SystemExit as exc:  # extract_and_verify.py exits when a key is missing
        raise AnalysisError("Configuración incompleta (" + _clean(exc) + "). Usa 'Resultados guardados'.") from None
    except ValueError:
        raise AnalysisError("La IA devolvió una respuesta que no es JSON válido. Vuelve a intentarlo o usa 'Resultados guardados'.") from None
    except Exception as exc:  # 503, timeouts, network
        detail = _clean(exc)
        hint = " (servidor de Gemini saturado)" if "503" in detail else ""
        raise AnalysisError(f"No se pudo analizar con la IA{hint}: {detail}. Usa 'Resultados guardados'.") from None
    extraction = out["extraction"]
    result = {"case_id": case_id, "extraction": extraction, "source": "real",
              "model": extraction.get("model"), "timestamp": datetime.now().astimezone().isoformat(timespec="minutes"),
              "case_hash": case_hash(case_id)}
    save_cache(result)
    return result


# ---------- cache (real results only) ----------
def cache_path(case_id: str) -> Path:
    return CACHE_DIR / f"{case_id}.json"


def save_cache(result: dict) -> None:
    if result.get("source") != "real":
        raise ValueError("Only real AI results can be cached")
    CACHE_DIR.mkdir(exist_ok=True)
    data = {k: result[k] for k in ("case_id", "extraction", "source", "model", "timestamp", "case_hash")}
    cache_path(result["case_id"]).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def load_cache(case_id: str) -> tuple[dict | None, str]:
    """Return (result, status) with status 'ok', 'missing' or 'stale'."""
    p = cache_path(case_id)
    if not p.exists():
        return None, "missing"
    data = json.loads(p.read_text(encoding="utf-8"))
    if data.get("case_hash") != case_hash(case_id):
        return None, "stale"
    return data, "ok"


# ---------- checks and presentation ----------
def _reason_es(reason: str) -> str:
    if reason.startswith("quote found"):
        return "Cita encontrada en la página"
    if reason.startswith("missing"):
        return "Falta: no aparece en los documentos"
    if reason.startswith("quote NOT found"):
        return "Cita NO encontrada: posible invención"
    m = re.match(r"payslip ([\d.]+) € ≠ contract ([\d.]+) € \(([\d.]+) / ([\d.]+) payments\)", reason)
    if m:
        pay, exp, annual, n = (float(x) for x in m.groups())
        return f"La nómina ({fmt_eur(pay)}) no cuadra con el contrato ({fmt_eur(exp)} = {fmt_eur(annual)} / {n:g} pagas)"
    if reason.startswith("dismissal date is not after"):
        return "La fecha de despido no es posterior a la de inicio"
    return reason


def fmt_value(field: str, value) -> str:
    if value in (None, "", "null"):
        return "—"
    if field in ("dismissal_date", "start_date"):
        try:
            return fmt_date(date.fromisoformat(str(value)))
        except ValueError:
            return str(value)
    if field in ("annual_salary_contract", "monthly_salary_payslip", "agreement_min_annual_salary"):
        n = parse_es_number(value)
        return fmt_eur(n) if n is not None else str(value)
    return str(value)


def _ranges(nums: list[int]) -> str:
    if not nums:
        return "ninguna"
    out, start, prev = [], nums[0], nums[0]
    for n in nums[1:] + [None]:
        if n is not None and n == prev + 1:
            prev = n
            continue
        out.append(f"{start}" if start == prev else f"{start}–{prev}")
        if n is not None:
            start = prev = n
    return ", ".join(out)


def evaluate(result: dict) -> dict:
    """Run all deterministic checks on an AI extraction and build what the UI shows."""
    case_id, extraction = result["case_id"], result["extraction"]
    document = read_case(case_id)
    base = verify(extraction, document)
    fields_out = {k: dict(v, reason_es=_reason_es(v["reason"])) for k, v in base["fields"].items()}
    flags = list(base["flags"])
    flags += agreement_checks(extraction, document, fields_out)
    flags += quote_quality(fields_out)

    rows = []
    for name, f in fields_out.items():
        rows.append({"field": name, "label": FIELD_LABELS.get(name, name), "value": f.get("value"),
                     "value_fmt": fmt_value(name, f.get("value")), "quote": f.get("quote") or "",
                     "page": f.get("page") if isinstance(f.get("page"), int) and f.get("page") > 0 else None,
                     "status": f["status"], "reason": f["reason_es"]})
    rows.sort(key=lambda r: (r["status"] != "red", list(fields_out).index(r["field"])))

    pages = split_pages(document)
    cited = sorted({r["page"] for r in rows if r["page"] in pages})
    not_cited = [p for p in sorted(pages) if p not in cited]
    dismissal = None
    dis = fields_out.get("dismissal_date", {})
    if dis.get("value") not in (None, "", "null"):
        try:
            dismissal = date.fromisoformat(str(dis["value"]))
        except ValueError:
            dismissal = None
    return {
        "case_id": case_id, "rows": rows, "flags": sorted(set(flags)),
        "n_green": sum(r["status"] == "green" for r in rows), "n_red": sum(r["status"] == "red" for r in rows),
        "coverage": {"total": len(pages), "sent": len(pages), "cited": cited, "not_cited": not_cited,
                     "not_cited_txt": _ranges(not_cited)},
        "dismissal_date": dismissal, "pages": pages,
    }


def deadline_for(evaluation: dict, arrival: date) -> dict:
    return deadline_status(evaluation["dismissal_date"], arrival)


def source_line(result: dict) -> str:
    if result["source"] == "mock":
        return "Simulado (solo pruebas, sin IA)"
    when = datetime.fromisoformat(result["timestamp"]) if result.get("timestamp") else None
    stamp = f", el {when:%d/%m/%Y} a las {when:%H:%M}" if when else ""
    return f"Resultado de una ejecución real con {result.get('model') or 'Gemini'}{stamp}"


def approval_markdown(evaluation: dict, result: dict, deadline: dict, reviewer: str, reviewed: list[str], doubtful: list[str]) -> str:
    now = datetime.now().astimezone()
    lines = [f"# Ficha verificada · {evaluation['case_id']}", "",
             f"- Aprobada por: **{reviewer}**", f"- Fecha y hora: {now:%d/%m/%Y %H:%M}",
             f"- Origen del análisis: {source_line(result)}", f"- Plazo: {deadline['message']}", "",
             "| Campo | Valor | Cita literal | Pág. | Estado | Motivo |", "|---|---|---|---|---|---|"]
    for r in evaluation["rows"]:
        estado = "🔴" if r["status"] == "red" else ("🟠 dudoso" if r["field"] in doubtful else "🟢")
        lines.append(f"| {r['label']} | {r['value_fmt']} | {r['quote'].replace('|', '/')} | {r['page'] or '—'} | {estado} | {r['reason']} |")
    cov = evaluation["coverage"]
    lines += ["", f"**Cobertura:** {cov['total']} páginas recibidas · {cov['sent']} enviadas a la IA · "
              f"{len(cov['cited'])} citadas en la ficha. Páginas no citadas: {cov['not_cited_txt']}.", "",
              "**Revisado por el abogado:** " + (", ".join(FIELD_LABELS.get(f, f) for f in reviewed) or "—")]
    pending = [r["label"] for r in evaluation["rows"] if r["value"] in (None, "", "null")]
    if pending:
        lines.append("**Pendiente:** " + ", ".join(pending))
    lines += ["", "_Borrador generado con IA y verificado por código; revisado y aprobado por un abogado "
              "(deber de verificación, Circular 3/2026 del CGAE)._"]
    return "\n".join(lines)
