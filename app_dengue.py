# ================================================================
# SISTEMA EXPERTO: DIAGNÓSTICO PRELIMINAR DE DENGUE
# Interfaz Web con Streamlit
# Trabajo Práctico N°2 — Sistemas Inteligentes
# Esteche Guadalupe y Fleita Dana
# ================================================================

import streamlit as st
from sistema_experto_dengue import BaseConocimiento, MotorInferencia

# ── Configuración de página ──────────────────────────────────────
st.set_page_config(
    page_title="Sistema Experto — Dengue",
    page_icon="",
    layout="centered",
)

# ── Estilos ──────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Source+Serif+4:wght@400;600&display=swap');

    .stApp {
        max-width: 820px;
        margin: 0 auto;
        font-family: 'DM Sans', sans-serif;
    }

    /* ── Header ── */
    .app-header {
        background: #0d2137;
        border-radius: 14px;
        padding: 2.25rem 2rem 1.75rem;
        margin-bottom: 2rem;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    .app-header::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -20%;
        width: 300px;
        height: 300px;
        background: radial-gradient(circle, rgba(72,201,176,0.15) 0%, transparent 70%);
        pointer-events: none;
    }
    .app-header::after {
        content: '';
        position: absolute;
        bottom: -40%;
        left: -10%;
        width: 250px;
        height: 250px;
        background: radial-gradient(circle, rgba(46,134,193,0.12) 0%, transparent 70%);
        pointer-events: none;
    }
    .app-header h1 {
        font-family: 'Source Serif 4', Georgia, serif;
        font-size: 1.6rem;
        font-weight: 600;
        color: #ffffff;
        margin: 0 0 0.3rem;
        letter-spacing: -0.01em;
        position: relative;
    }
    .header-divider {
        width: 48px;
        height: 2px;
        background: #48c9b0;
        margin: 0.75rem auto;
        border-radius: 1px;
    }
    .app-header p {
        font-size: 0.78rem;
        color: rgba(255,255,255,0.55);
        margin: 0;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        position: relative;
    }

    /* ── Grupo de síntomas ── */
    .grupo-header {
        display: flex;
        align-items: center;
        gap: 10px;
        margin: 1.5rem 0 0.75rem;
    }
    .grupo-icon {
        width: 28px;
        height: 28px;
        border-radius: 7px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 13px;
        font-weight: 600;
        flex-shrink: 0;
    }
    .grupo-icon-base { background: #eaf2f8; color: #1a5276; }
    .grupo-icon-comp { background: #e8f8f5; color: #0e6655; }
    .grupo-icon-alarma { background: #fef5e7; color: #7e5109; }
    .grupo-icon-grave { background: #fdedec; color: #922b21; }
    .grupo-label {
        font-size: 0.82rem;
        font-weight: 600;
        color: #4a5568;
        letter-spacing: 0.03em;
        text-transform: uppercase;
    }

    /* ── Diagnóstico ── */
    .dx-card {
        border-radius: 12px;
        padding: 1.75rem 1.5rem;
        text-align: center;
        margin: 1.5rem 0;
        position: relative;
    }
    .dx-indicator {
        width: 14px;
        height: 14px;
        border-radius: 50%;
        display: inline-block;
        margin-bottom: 10px;
    }
    .dx-label {
        font-family: 'Source Serif 4', Georgia, serif;
        font-size: 1.35rem;
        font-weight: 600;
        margin: 0 0 6px;
    }
    .dx-action {
        font-size: 0.92rem;
        margin: 0;
        line-height: 1.5;
    }
    .dx-grave {
        background: #fdf2f2;
        border: 1.5px solid #e74c3c;
    }
    .dx-grave .dx-indicator { background: #e74c3c; box-shadow: 0 0 0 4px rgba(231,76,60,0.15); }
    .dx-grave .dx-label { color: #922b21; }
    .dx-grave .dx-action { color: #a93226; }

    .dx-alarma {
        background: #fef9f0;
        border: 1.5px solid #e67e22;
    }
    .dx-alarma .dx-indicator { background: #e67e22; box-shadow: 0 0 0 4px rgba(230,126,34,0.15); }
    .dx-alarma .dx-label { color: #7e5109; }
    .dx-alarma .dx-action { color: #935b11; }

    .dx-clasico {
        background: #fefcf3;
        border: 1.5px solid #d4ac0d;
    }
    .dx-clasico .dx-indicator { background: #d4ac0d; box-shadow: 0 0 0 4px rgba(212,172,13,0.15); }
    .dx-clasico .dx-label { color: #7d6608; }
    .dx-clasico .dx-action { color: #8b7210; }

    .dx-posible {
        background: #f3f8fc;
        border: 1.5px solid #2e86c1;
    }
    .dx-posible .dx-indicator { background: #2e86c1; box-shadow: 0 0 0 4px rgba(46,134,193,0.15); }
    .dx-posible .dx-label { color: #1a5276; }
    .dx-posible .dx-action { color: #1f6fa3; }

    .dx-no {
        background: #f2faf7;
        border: 1.5px solid #27ae60;
    }
    .dx-no .dx-indicator { background: #27ae60; box-shadow: 0 0 0 4px rgba(39,174,96,0.15); }
    .dx-no .dx-label { color: #1e8449; }
    .dx-no .dx-action { color: #239b56; }

    /* ── Reglas ── */
    .reglas-titulo {
        font-size: 0.8rem;
        font-weight: 600;
        color: #4a5568;
        letter-spacing: 0.03em;
        text-transform: uppercase;
        margin-bottom: 0.75rem;
        padding-bottom: 0.5rem;
        border-bottom: 1.5px solid #e2e8f0;
    }
    .regla-item {
        display: flex;
        align-items: flex-start;
        gap: 10px;
        padding: 0.6rem 0;
        border-bottom: 1px solid #f1f5f9;
        font-size: 0.88rem;
        color: #4a5568;
    }
    .regla-item:last-child { border-bottom: none; }
    .regla-id {
        background: #0d2137;
        color: #48c9b0;
        font-family: 'DM Sans', monospace;
        font-weight: 600;
        font-size: 0.72rem;
        padding: 3px 8px;
        border-radius: 4px;
        flex-shrink: 0;
        letter-spacing: 0.02em;
    }

    /* ── Footer ── */
    .disclaimer {
        margin-top: 1.75rem;
        padding: 0.85rem 1.25rem;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        font-size: 0.8rem;
        color: #718096;
        text-align: center;
        line-height: 1.5;
    }

    /* ── Separador ── */
    .sep {
        height: 1px;
        background: #e2e8f0;
        margin: 1.5rem 0;
        border: none;
    }

    /* ── Botón ── */
    .stButton > button[kind="primary"] {
        background: #0d2137 !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.8rem 2rem !important;
        font-family: 'DM Sans', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.92rem !important;
        letter-spacing: 0.02em !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button[kind="primary"]:hover {
        background: #143352 !important;
    }

    /* ── Ocultar decoración Streamlit ── */
    header[data-testid="stHeader"] { background: transparent; }
    .stDeployButton { display: none; }
</style>
""", unsafe_allow_html=True)

# ── Header ───────────────────────────────────────────────────────
st.markdown("""
<div class="app-header">
    <h1>Sistema Experto — Diagnóstico de Dengue</h1>
    <div class="header-divider"></div>
    <p>Sistemas Inteligentes &middot; Universidad de la Cuenca del Plata &middot; 2026</p>
</div>
""", unsafe_allow_html=True)

# ── Instanciar BC y MI ───────────────────────────────────────────
bc = BaseConocimiento()
mi = MotorInferencia(bc)

# ── Grupos de síntomas ───────────────────────────────────────────
GRUPOS = [
    ("Síntomas base",         "grupo-icon-base",   "I",
     ["fiebre_alta", "cefalea", "dolor_retroocular", "mialgia"]),
    ("Síntomas complementarios", "grupo-icon-comp", "II",
     ["rash", "nauseas"]),
    ("Señales de alarma",     "grupo-icon-alarma", "III",
     ["sangrado", "dolor_abdominal", "vomitos_persistentes",
      "acumulacion_liquidos", "letargo"]),
    ("Criterio de gravedad",  "grupo-icon-grave",  "IV",
     ["shock"]),
]

PREGUNTAS = {var: preg for var, preg in bc.SINTOMAS}

# ── Recolectar síntomas ─────────────────────────────────────────
hechos = {}

for nombre, icon_cls, numero, variables in GRUPOS:
    st.markdown(f"""
    <div class="grupo-header">
        <div class="grupo-icon {icon_cls}">{numero}</div>
        <span class="grupo-label">{nombre}</span>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(2)
    for i, var in enumerate(variables):
        col = cols[i % 2]
        label = PREGUNTAS[var].strip("¿?")
        hechos[var] = col.checkbox(label, key=var)

st.markdown('<div class="sep"></div>', unsafe_allow_html=True)

# ── Botón ────────────────────────────────────────────────────────
if st.button("Realizar diagnóstico", type="primary", use_container_width=True):

    agenda = mi.inferir(hechos)
    diagnostico = mi.obtener_diagnostico(agenda)

    RESULTADOS = {
        "DENGUE_GRAVE": {
            "etiqueta": "Dengue grave",
            "accion": "Derivación inmediata a hospital. Riesgo vital.",
            "clase": "dx-grave",
        },
        "DENGUE_CON_ALARMA": {
            "etiqueta": "Dengue con señales de alarma",
            "accion": "Internación urgente. Monitoreo estricto.",
            "clase": "dx-alarma",
        },
        "DENGUE_CLASICO": {
            "etiqueta": "Dengue clásico",
            "accion": "Manejo ambulatorio. Hidratación y reposo.",
            "clase": "dx-clasico",
        },
        "POSIBLE_DENGUE": {
            "etiqueta": "Posible dengue",
            "accion": "Consulta médica. Laboratorio recomendado.",
            "clase": "dx-posible",
        },
        "NO_DENGUE": {
            "etiqueta": "Sin patrón de dengue",
            "accion": "Consultar otras causas del cuadro febril.",
            "clase": "dx-no",
        },
    }

    res = RESULTADOS[diagnostico]

    # ── Diagnóstico ──────────────────────────────────────────────
    st.markdown(f"""
    <div class="dx-card {res['clase']}">
        <div class="dx-indicator"></div>
        <div class="dx-label">{res['etiqueta']}</div>
        <p class="dx-action">{res['accion']}</p>
    </div>
    """, unsafe_allow_html=True)

    # ── Cadena de razonamiento ───────────────────────────────────
    if mi.reglas_disparadas:
        st.markdown('<div class="reglas-titulo">Cadena de razonamiento</div>',
                    unsafe_allow_html=True)
        for regla in mi.reglas_disparadas:
            st.markdown(f"""
            <div class="regla-item">
                <span class="regla-id">{regla['id']}</span>
                <span>{regla['descripcion']}</span>
            </div>
            """, unsafe_allow_html=True)

    # ── Resumen de síntomas ──────────────────────────────────────
    with st.expander("Ver detalle de síntomas ingresados"):
        col_si, col_no = st.columns(2)
        presentes = [var for var, val in hechos.items() if val]
        ausentes  = [var for var, val in hechos.items() if not val]
        with col_si:
            st.markdown("**Presentes**")
            for v in presentes:
                st.markdown(f"- `{v}`")
            if not presentes:
                st.caption("Ninguno")
        with col_no:
            st.markdown("**Ausentes**")
            for v in ausentes:
                st.markdown(f"- `{v}`")
            if not ausentes:
                st.caption("Ninguno")

    # ── Disclaimer ───────────────────────────────────────────────
    st.markdown("""
    <div class="disclaimer">
        <strong>Herramienta de apoyo académico.</strong>
        Este sistema no reemplaza el diagnóstico médico profesional ni el criterio clínico.
    </div>
    """, unsafe_allow_html=True)