"""Lexora Laboral · verified case file (Streamlit MVP).

Run from the repo root:  streamlit run mvp/app.py
"""

from __future__ import annotations

import html
import re
import sys
from datetime import date
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core  # noqa: E402

MODES = ["Resultados guardados", "Simulado (solo pruebas, sin IA)", "IA real (Gemini)"]
LEVEL_ICON = {"green": "🟢", "red": "🔴", "black": "⚫"}

st.set_page_config(page_title="Lexora Laboral · Ficha verificada", page_icon="⚖️", layout="wide")


def highlight(page_text: str, quote: str) -> str:
    """Escape the page and mark the quote (case-insensitive, whitespace-tolerant, like quote_exists)."""
    safe = html.escape(page_text.strip())
    if quote.strip():
        pattern = r"\s+".join(re.escape(html.escape(w)) for w in quote.split())
        safe = re.sub(f"({pattern})", r"<mark>\1</mark>", safe, flags=re.IGNORECASE)
    return f"<div style='white-space:pre-wrap;font-size:0.9rem'>{safe}</div>"


# ---------- sidebar ----------
with st.sidebar:
    st.header("Expediente")
    case_id = st.selectbox("Caso", core.list_cases(), index=len(core.list_cases()) - 1)
    mode = st.radio("Modo", MODES, index=0)
    arrival = st.date_input("Fecha de llegada del cliente", value=date.today(), format="DD/MM/YYYY")
    keys = core.key_status()
    st.caption(f"Clave de Gemini: {'encontrada ✅' if keys['gemini'] else 'no encontrada ❌'}")
    st.caption(f"Clave de LangSmith: {'encontrada ✅' if keys['langsmith'] else 'no encontrada ❌'}")
    if mode == MODES[2]:
        st.warning(core.FREE_TIER_NOTE)

st.title("Lexora Laboral · Ficha verificada del expediente")
st.caption("La IA lee y propone · el código comprueba · el abogado revisa lo dudoso y aprueba.")

# ---------- get a result ----------
result = None
if mode == MODES[0]:
    result, status = core.load_cache(case_id)
    if status == "missing":
        st.info("No hay resultado guardado para este caso: usa 'IA real' para analizarlo una vez.")
    elif status == "stale":
        st.warning("El expediente ha cambiado desde el último análisis: vuelve a analizarlo con 'IA real'.")
elif mode == MODES[1]:
    result = core.run_mock(case_id)
else:
    cached, status = core.load_cache(case_id)
    force = st.button("Volver a analizar con la IA") if cached else False
    if cached and not force:
        result = cached
        st.info("Mostrando el último análisis guardado. Pulsa 'Volver a analizar con la IA' para hacer uno nuevo.")
    else:
        with st.spinner("Analizando el expediente con la IA… (puede tardar hasta 4 minutos)"):
            try:
                result = core.run_real(case_id)
                st.success("Análisis nuevo guardado para el modo 'Resultados guardados'.")
            except core.AnalysisError as exc:
                st.error(str(exc))

if result is None:
    st.stop()

ev = core.evaluate(result)
dl = core.deadline_for(ev, arrival)
st.markdown(f"**Origen:** {core.source_line(result)}")

# ---------- summary ----------
c1, c2 = st.columns([1, 2])
with c1:
    m1, m2 = st.columns(2)
    m1.metric("🟢 Verificados", ev["n_green"])
    m2.metric("🔴 A revisar", ev["n_red"])
with c2:
    box = {"green": st.success, "red": st.error, "black": st.error}[dl["level"]]
    box(f"{LEVEL_ICON[dl['level']]} {dl['message']}")
    for w in dl["warnings"]:
        st.warning(w)
    st.caption("Solo festivos nacionales (en producción, calendario del juzgado). "
               "No tiene en cuenta la suspensión del plazo al presentar la papeleta en el SMAC.")

cov = ev["coverage"]
st.info(f"📄 **Cobertura del expediente:** {cov['total']} páginas recibidas · {cov['sent']} enviadas a la IA · "
        f"{len(cov['cited'])} citadas en la ficha. Páginas no citadas: {cov['not_cited_txt']}. "
        "Revísalas si pueden contener información relevante.")
if ev["flags"]:
    st.caption("Alertas: " + " · ".join(core.FLAG_LABELS.get(f, f) for f in ev["flags"]))

# ---------- case file ----------
st.subheader("Ficha del caso (lo que hay que revisar, arriba)")
reviewed, doubtful = [], []
for r in ev["rows"]:
    k = f"{case_id}_{r['field']}"
    is_doubtful = r["status"] == "green" and st.session_state.get(f"{k}_doubt", False)
    icon = "🔴" if r["status"] == "red" else ("🟠" if is_doubtful else "🟢")
    page_txt = f"pág. {r['page']}" if r["page"] else "sin página"
    with st.container(border=True):
        a, b = st.columns([3, 2])
        a.markdown(f"{icon} **{r['label']}:** {r['value_fmt']}  \n_{r['reason']}_")
        if r["quote"]:
            a.markdown(f"> «{r['quote']}» ({page_txt})")
        if r["status"] == "red" or is_doubtful:
            if b.checkbox("Revisado por el abogado", key=f"{k}_rev"):
                reviewed.append(r["field"])
        if r["status"] == "green":
            if b.checkbox("Marcar como dudoso", key=f"{k}_doubt"):
                doubtful.append(r["field"])
        if r["page"]:
            with a.expander(f"Ver la página {r['page']} con la cita resaltada"):
                st.markdown(highlight(ev["pages"][r["page"]], r["quote"]), unsafe_allow_html=True)

# ---------- approval ----------
st.subheader("Aprobación")
to_review = [r["field"] for r in ev["rows"] if r["status"] == "red" or r["field"] in doubtful]
reviewer = st.text_input("Abogado que revisa", key=f"{case_id}_reviewer")
missing = [f for f in to_review if f not in reviewed]
ready = bool(reviewer.strip()) and not missing
if not ready:
    st.caption(f"Para aprobar: escribe tu nombre y marca como revisados los {len(missing)} campos pendientes."
               if missing else "Para aprobar: escribe tu nombre.")
md = core.approval_markdown(ev, result, dl, reviewer.strip() or "—", reviewed, doubtful)
st.download_button("Aprobar ficha y descargarla (.md)", md, file_name=f"ficha_{case_id}_aprobada.md",
                   mime="text/markdown", disabled=not ready, type="primary")

st.divider()
st.caption("Borrador generado con IA y verificado por código. Debe revisarlo y aprobarlo un abogado "
           "(deber de verificación, Circular 3/2026 del CGAE). Expedientes ficticios.")
