"""Extra deterministic checks for the MVP (no AI here).

They run AFTER langsmith/verify.py, which stays untouched:
1. Quote quality (anti false-green): a green field must have a quote that is long enough and
   that really contains the extracted value (number, date or text).
2. Collective agreement: verify the two agreement fields and flag a salary below the minimum.
"""

from __future__ import annotations

import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

LANGSMITH_DIR = Path(__file__).resolve().parent.parent / "langsmith"
if str(LANGSMITH_DIR) not in sys.path:
    sys.path.insert(0, str(LANGSMITH_DIR))
from verify import quote_exists, split_pages  # noqa: E402

MIN_QUOTE_CHARS = 10  # "14 pagas" (8 chars) is too generic to verify anything
AGREEMENT_FIELDS = ["professional_group_level", "agreement_min_annual_salary"]
NUMBER_FIELDS = {"annual_salary_contract", "monthly_salary_payslip", "agreement_min_annual_salary"}
DATE_FIELDS = {"dismissal_date", "start_date"}
MONTHS = {"enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7,
          "agosto": 8, "septiembre": 9, "setiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12}


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", str(s)).lower()
    return re.sub(r"\s+", " ", s).strip()


def parse_es_number(value) -> float | None:
    """Accept 22400, 22400.0, "22.400", "21.000,50", "1.540,00 €"."""
    if value is None or value == "":
        return None
    if isinstance(value, (int, float)):
        return float(value)
    s = re.sub(r"[^\d,.\-]", "", str(value))
    if not s:
        return None
    if "," in s:  # Spanish format: dots are thousands, comma is decimal
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", s):  # "22.400" = 22400
        s = s.replace(".", "")
    try:
        return float(s)
    except ValueError:
        return None


def numbers_in_text(text: str) -> list[float]:
    found = re.findall(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?", text)
    return [n for n in (parse_es_number(x) for x in found) if n is not None]


def dates_in_text(text: str) -> list[date]:
    out = []
    for d, m, y in re.findall(r"(\d{1,2}) de ([a-záéíóú]+) de (\d{4})", _norm(text)):
        if m in MONTHS:
            try:
                out.append(date(int(y), MONTHS[m], int(d)))
            except ValueError:
                pass
    for d, m, y in re.findall(r"(\d{1,2})[./-](\d{1,2})[./-](\d{4})", text):
        try:
            out.append(date(int(y), int(m), int(d)))
        except ValueError:
            pass
    return out


def value_in_quote(field: str, value, quote: str) -> bool:
    if field in NUMBER_FIELDS:
        v = parse_es_number(value)
        return v is not None and any(abs(v - n) < 0.01 for n in numbers_in_text(quote))
    if field in DATE_FIELDS:
        try:
            v = date.fromisoformat(str(value))
        except ValueError:
            return False
        return v in dates_in_text(quote)
    return _norm(value) in _norm(quote)


def quote_quality(fields_out: dict) -> list[str]:
    """Turn green fields red when the quote is too short or does not contain the value."""
    flags = []
    for name, f in fields_out.items():
        if f.get("status") != "green":
            continue
        quote = f.get("quote") or ""
        if len(quote.strip()) < MIN_QUOTE_CHARS:
            f.update(status="red", reason_es="Cita demasiado corta o ambigua: no basta para verificar el dato")
            flags.append(f"weak_quote_{name}")
        elif not value_in_quote(name, f.get("value"), quote):
            f.update(status="red", reason_es="La cita no contiene el valor extraído: posible error de interpretación")
            flags.append(f"value_not_in_quote_{name}")
    return flags


def file_has_agreement_table(document_text: str) -> bool:
    return "tabla salarial" in _norm(document_text)


def agreement_checks(extraction: dict, document_text: str, fields_out: dict) -> list[str]:
    """Only when the file contains a salary table. Adds the two agreement fields to fields_out."""
    if not file_has_agreement_table(document_text):
        return []
    flags = []
    pages = split_pages(document_text)
    fields = extraction.get("fields", {})
    for name in AGREEMENT_FIELDS:
        item = fields.get(name) or {}
        value, quote, page = item.get("value"), item.get("quote", ""), item.get("page")
        try:
            page = int(page)
        except (TypeError, ValueError):
            page = -1
        if value in (None, "", "null"):
            fields_out[name] = {"value": None, "status": "red", "reason_es": "Falta: no aparece en los documentos"}
            flags.append(f"missing_{name}")
        elif quote_exists(quote, page, pages):
            fields_out[name] = {"value": value, "quote": quote, "page": page, "status": "green", "reason_es": "Cita encontrada en la página"}
        else:
            fields_out[name] = {"value": value, "quote": quote, "page": page, "status": "red", "reason_es": "Cita NO encontrada: posible invención"}
            flags.append(f"unverified_{name}")

    group = fields_out.get("professional_group_level", {})
    minimum = fields_out.get("agreement_min_annual_salary", {})
    if group.get("value") and minimum.get("status") == "green" and _norm(group["value"]) not in _norm(minimum.get("quote", "")):
        minimum.update(status="red", reason_es="La fila citada de la tabla no corresponde al grupo y nivel del contrato")
        flags.append("agreement_row_mismatch")

    annual = parse_es_number((fields.get("annual_salary_contract") or {}).get("value"))
    min_value = parse_es_number(minimum.get("value"))
    if annual is not None and min_value is not None and minimum.get("status") == "green" and annual < min_value:
        diff = min_value - annual
        minimum.update(status="red", reason_es=(
            f"Salario del contrato ({fmt_eur(annual)}) por debajo del mínimo del convenio ({fmt_eur(min_value)}). "
            f"Diferencia anual: {fmt_eur(diff)} (posible reclamación de cantidad; revisar jornada, año de la tabla y prescripción)"))
        flags.append("below_agreement_minimum")
    return flags


def fmt_eur(x: float) -> str:
    s = f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return (s[:-3] if s.endswith(",00") else s) + " €"
