"""
Agropellet - Sistema de Gestión Agroindustrial
Versión 1.0 | Desarrollado para Agropellet S.A.
"""

import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime, date
import os
import json
import io

# ─────────────────────────────────────────────
# CONFIGURACIÓN GENERAL DE LA PÁGINA
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Agropellet — Sistema de Gestión",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# ESTILOS CSS PERSONALIZADOS
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Fuentes ──────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

/* ── Variables de color ───────────────── */
:root {
    --verde-campo:   #2D6A4F;
    --verde-claro:   #40916C;
    --verde-suave:   #B7E4C7;
    --tierra:        #6B4C2A;
    --arena:         #F5F0E8;
    --blanco:        #FFFFFF;
    --gris-borde:    #E2E0DB;
    --gris-texto:    #5A5A5A;
    --acento:        #D4A843;
    --rojo-alerta:   #C0392B;
    --fondo-sidebar: #1A3A2A;
}

/* ── Reset y base ─────────────────────── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* ── Fondo principal ──────────────────── */
.stApp {
    background-color: var(--arena);
}

/* ── Sidebar ──────────────────────────── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1A3A2A 0%, #0F2418 100%);
    border-right: 2px solid var(--verde-campo);
}

[data-testid="stSidebar"] * {
    color: #E8F5E9 !important;
}

[data-testid="stSidebar"] .stRadio label {
    font-size: 0.95rem;
    font-weight: 500;
    padding: 6px 0;
    cursor: pointer;
}

/* ── Tarjeta contenedor ───────────────── */
.card {
    background: var(--blanco);
    border-radius: 12px;
    padding: 28px 32px;
    margin-bottom: 20px;
    border: 1px solid var(--gris-borde);
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}

/* ── Encabezados de módulo ────────────── */
.modulo-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 24px;
    padding-bottom: 16px;
    border-bottom: 2px solid var(--verde-suave);
}

.modulo-titulo {
    font-size: 1.6rem;
    font-weight: 700;
    color: var(--verde-campo);
    letter-spacing: -0.02em;
    margin: 0;
}

.modulo-subtitulo {
    font-size: 0.88rem;
    color: var(--gris-texto);
    margin: 0;
    font-weight: 400;
}

/* ── KPI Cards ────────────────────────── */
.kpi-card {
    background: var(--blanco);
    border-radius: 10px;
    padding: 20px 24px;
    border-left: 4px solid var(--verde-campo);
    box-shadow: 0 1px 4px rgba(0,0,0,0.08);
}

.kpi-valor {
    font-size: 2rem;
    font-weight: 700;
    color: var(--verde-campo);
    font-family: 'DM Mono', monospace;
    line-height: 1;
}

.kpi-label {
    font-size: 0.78rem;
    color: var(--gris-texto);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 6px;
    font-weight: 500;
}

.kpi-card.acento {
    border-left-color: var(--acento);
}
.kpi-card.acento .kpi-valor {
    color: var(--tierra);
}

.kpi-card.alerta {
    border-left-color: var(--rojo-alerta);
}
.kpi-card.alerta .kpi-valor {
    color: var(--rojo-alerta);
}

/* ── Botón de exportar ────────────────── */
.stDownloadButton > button {
    background: linear-gradient(135deg, var(--verde-campo), var(--verde-claro)) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 24px !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.02em !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 2px 8px rgba(45,106,79,0.3) !important;
}

.stDownloadButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 14px rgba(45,106,79,0.4) !important;
}

/* ── Botón primario general ───────────── */
.stButton > button[kind="primary"], 
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #2D6A4F, #40916C) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 10px 28px !important;
    transition: all 0.2s ease !important;
}

.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 12px rgba(45,106,79,0.35) !important;
}

/* ── Inputs ───────────────────────────── */
.stTextInput input, .stNumberInput input, .stSelectbox select,
.stDateInput input, .stTextArea textarea {
    border: 1.5px solid var(--gris-borde) !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    transition: border-color 0.2s ease !important;
}

.stTextInput input:focus, .stNumberInput input:focus,
.stTextArea textarea:focus {
    border-color: var(--verde-campo) !important;
    box-shadow: 0 0 0 3px rgba(45,106,79,0.12) !important;
}

/* ── Tabla de datos ───────────────────── */
[data-testid="stDataFrame"] {
    border-radius: 10px !important;
    overflow: hidden !important;
    border: 1px solid var(--gris-borde) !important;
}

/* ── Mensajes de éxito/error ──────────── */
.stSuccess {
    background-color: #E8F5E9 !important;
    border-color: var(--verde-campo) !important;
    color: var(--verde-campo) !important;
    border-radius: 8px !important;
}

/* ── Logo y marca en sidebar ──────────── */
.sidebar-logo {
    text-align: center;
    padding: 24px 16px 20px;
    border-bottom: 1px solid rgba(255,255,255,0.12);
    margin-bottom: 16px;
}

.sidebar-logo-titulo {
    font-size: 1.5rem;
    font-weight: 700;
    color: #B7E4C7;
    letter-spacing: 0.04em;
}

.sidebar-logo-sub {
    font-size: 0.7rem;
    color: rgba(255,255,255,0.5);
    letter-spacing: 0.12em;
    text-transform: uppercase;
}

/* ── Chat bubble ──────────────────────── */
.chat-user {
    background: #E8F5E9;
    border-radius: 12px 12px 4px 12px;
    padding: 12px 16px;
    margin: 8px 0 8px 40px;
    font-size: 0.9rem;
    color: #1A3A2A;
    border: 1px solid var(--verde-suave);
}

.chat-bot {
    background: var(--blanco);
    border-radius: 12px 12px 12px 4px;
    padding: 12px 16px;
    margin: 8px 40px 8px 0;
    font-size: 0.9rem;
    color: #2c2c2c;
    border: 1px solid var(--gris-borde);
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
}

.chat-label-user { text-align: right; font-size: 0.72rem; color: var(--gris-texto); margin-bottom: 2px; }
.chat-label-bot  { text-align: left;  font-size: 0.72rem; color: var(--gris-texto); margin-bottom: 2px; }

/* ── Badge estado ─────────────────────── */
.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
}
.badge-ok    { background:#D1FAE5; color:#065F46; }
.badge-warn  { background:#FEF3C7; color:#92400E; }
.badge-alert { background:#FEE2E2; color:#991B1B; }

/* ── Divider decorativo ───────────────── */
.divider-verde {
    border: none;
    border-top: 2px solid var(--verde-suave);
    margin: 20px 0;
}

/* ── Ocultar elementos Streamlit no deseados ── */
#MainMenu { visibility: hidden; }
footer    { visibility: hidden; }
header    { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# BASE DE DATOS SQLite
# ─────────────────────────────────────────────
DB_PATH = "agropellet.db"

def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn = get_conn()
    c = conn.cursor()

    # Lotes de alfalfa
    c.execute("""
        CREATE TABLE IF NOT EXISTS lotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            hectareas REAL NOT NULL,
            fecha_siembra DATE NOT NULL,
            variedad TEXT,
            estado TEXT DEFAULT 'Activo',
            alerta_drone TEXT,
            toneladas_cosechadas REAL DEFAULT 0,
            observaciones TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Cosechas por lote
    c.execute("""
        CREATE TABLE IF NOT EXISTS cosechas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lote_id INTEGER NOT NULL,
            fecha DATE NOT NULL,
            corte_numero INTEGER,
            toneladas REAL NOT NULL,
            fardos INTEGER,
            calidad TEXT,
            observaciones TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (lote_id) REFERENCES lotes(id)
        )
    """)

    # Producción pellet
    c.execute("""
        CREATE TABLE IF NOT EXISTS produccion_pellet (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha DATE NOT NULL,
            materia_prima_kg REAL NOT NULL,
            pellet_producido_kg REAL NOT NULL,
            horas_maquina REAL NOT NULL,
            lote_origen TEXT,
            humedad_mp REAL,
            proteina_pellet REAL,
            operador TEXT,
            observaciones TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Stock de pellets
    c.execute("""
        CREATE TABLE IF NOT EXISTS stock_pellet (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha DATE NOT NULL,
            tipo_movimiento TEXT NOT NULL,
            cantidad_kg REAL NOT NULL,
            destino_origen TEXT,
            numero_lote TEXT,
            observaciones TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Análisis de suelo
    c.execute("""
        CREATE TABLE IF NOT EXISTS analisis_suelo (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lote_id INTEGER,
            lote_nombre TEXT,
            fecha_muestreo DATE NOT NULL,
            laboratorio TEXT,
            profundidad_cm REAL DEFAULT 20,
            nitrogeno REAL,
            fosforo REAL,
            potasio REAL,
            ph REAL,
            salinidad REAL,
            materia_organica REAL,
            conductividad REAL,
            recomendacion TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Configuración
    c.execute("""
        CREATE TABLE IF NOT EXISTS configuracion (
            clave TEXT PRIMARY KEY,
            valor TEXT
        )
    """)

    # Historial de chat
    c.execute("""
        CREATE TABLE IF NOT EXISTS chat_historial (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rol TEXT NOT NULL,
            mensaje TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

# ─────────────────────────────────────────────
# UTILIDADES
# ─────────────────────────────────────────────
def df_to_excel(df: pd.DataFrame, sheet_name="Datos") -> bytes:
    """Convierte un DataFrame a bytes de Excel formateado."""
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name=sheet_name)
        ws = writer.sheets[sheet_name]
        from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
        from openpyxl.utils import get_column_letter

        header_font  = Font(bold=True, color="FFFFFF", size=11, name="Calibri")
        header_fill  = PatternFill("solid", fgColor="2D6A4F")
        header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
        thin_border  = Border(
            left=Side(style='thin', color='D0D0D0'),
            right=Side(style='thin', color='D0D0D0'),
            bottom=Side(style='thin', color='D0D0D0'),
        )

        for col_idx, cell in enumerate(ws[1], 1):
            cell.font      = header_font
            cell.fill      = header_fill
            cell.alignment = header_align
            col_letter     = get_column_letter(col_idx)
            max_len = max(
                len(str(cell.value)) if cell.value else 0,
                *[len(str(ws[f"{col_letter}{row}"].value or "")) for row in range(2, ws.max_row + 1)]
            )
            ws.column_dimensions[col_letter].width = min(max_len + 4, 40)

        row_fill_alt = PatternFill("solid", fgColor="F0F9F4")
        for row_idx, row in enumerate(ws.iter_rows(min_row=2), 2):
            for cell in row:
                cell.border    = thin_border
                cell.alignment = Alignment(vertical="center")
                if row_idx % 2 == 0:
                    cell.fill = row_fill_alt

        ws.row_dimensions[1].height = 28
        ws.freeze_panes = "A2"

    return output.getvalue()

def get_config(clave: str, default: str = "") -> str:
    conn = get_conn()
    c    = conn.cursor()
    c.execute("SELECT valor FROM configuracion WHERE clave=?", (clave,))
    row  = c.fetchone()
    conn.close()
    return row[0] if row else default

def set_config(clave: str, valor: str):
    conn = get_conn()
    c    = conn.cursor()
    c.execute("INSERT OR REPLACE INTO configuracion (clave, valor) VALUES (?,?)", (clave, valor))
    conn.commit()
    conn.close()

def interpretar_ph(ph):
    if ph is None: return ""
    if ph < 5.5:   return "🔴 Muy ácido"
    if ph < 6.5:   return "🟡 Ácido"
    if ph <= 7.5:  return "🟢 Neutro (óptimo)"
    if ph <= 8.5:  return "🟡 Alcalino"
    return "🔴 Muy alcalino"

def interpretar_salinidad(s):
    if s is None: return ""
    if s < 2:    return "🟢 Apta"
    if s < 4:    return "🟡 Moderada"
    if s < 8:    return "🔴 Alta — riesgo alfalfa"
    return "🔴 Muy alta — no apta"

# ─────────────────────────────────────────────
# SIDEBAR / NAVEGACIÓN
# ─────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div class="sidebar-logo">
            <div style="font-size:2.2rem; margin-bottom:6px;">🌿</div>
            <div class="sidebar-logo-titulo">AGROPELLET</div>
            <div class="sidebar-logo-sub">Sistema de Gestión Agroindustrial</div>
        </div>
        """, unsafe_allow_html=True)

        menu = st.radio(
            "Navegación",
            options=[
                "🏠  Dashboard",
                "🌾  Campos de Alfalfa",
                "⚙️  Planta Pelletera",
                "🔬  Análisis de Suelo",
                "💬  Asesor IA",
                "⚙️  Configuración",
            ],
            label_visibility="collapsed",
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # ──────────────────────────────────────────
        # CALCULADORA COMERCIAL AGROPELLET
        # ──────────────────────────────────────────
        with st.expander("🧮 Calculadora Comercial", expanded=False):

            seccion_calc = st.radio(
                "Seleccioná una herramienta:",
                ["💵 Moneda", "📐 Hectáreas", "🌾 Kilos", "💰 Precios"],
                key="calc_seccion",
                label_visibility="collapsed",
            )

            st.markdown(
                "<hr style='border:none;border-top:1px solid rgba(255,255,255,0.12);margin:8px 0 12px;'>",
                unsafe_allow_html=True,
            )

            # ── 1. CONVERSIÓN DE MONEDA ────────────
            if seccion_calc == "💵 Moneda":
                st.caption("Conversión rápida ARS / USD")
                tipo_cambio = st.number_input(
                    "Tipo de cambio del día ($)",
                    min_value=1.0, value=1000.0, step=10.0,
                    key="calc_tc",
                )
                direccion = st.radio(
                    "Dirección:",
                    ["USD → ARS", "ARS → USD"],
                    key="calc_dir_moneda",
                    horizontal=True,
                )
                monto = st.number_input(
                    "Monto a convertir",
                    min_value=0.0, value=0.0, step=100.0,
                    key="calc_monto",
                )
                if direccion == "USD → ARS":
                    res = monto * tipo_cambio
                    st.success(f"**$ {res:,.2f} ARS**")
                else:
                    res = monto / tipo_cambio if tipo_cambio > 0 else 0
                    st.success(f"**USD {res:,.2f}**")

            # ── 2. CONVERSIÓN DE HECTÁREAS ─────────
            elif seccion_calc == "📐 Hectáreas":
                st.caption("Conversión de superficie")
                has_conv = st.number_input(
                    "Hectáreas (ha)",
                    min_value=0.0, value=1.0, step=0.5,
                    key="calc_has_conv",
                )
                m2 = has_conv * 10_000
                st.info(f"**{has_conv:,.2f} ha** = **{m2:,.0f} m²**")
                if has_conv >= 100:
                    km2 = has_conv / 100
                    st.info(f"También equivale a **{km2:,.2f} km²**")

            # ── 3. RENDIMIENTO EN KILOS ────────────
            elif seccion_calc == "🌾 Kilos":
                st.caption("Volumen total de producción")
                has_prod = st.number_input(
                    "Hectáreas a producir",
                    min_value=0.0, value=1.0, step=1.0,
                    key="calc_has_prod",
                )
                rendimiento = st.number_input(
                    "Rendimiento estimado por ha (kg)",
                    min_value=0.0, value=2000.0, step=100.0,
                    key="calc_rend",
                )
                total_kg = has_prod * rendimiento
                total_tn = total_kg / 1000
                st.warning(f"**{total_kg:,.0f} kg**")
                st.warning(f"**{total_tn:,.2f} Toneladas**")

            # ── 4. VALOR DE CONTRATO ───────────────
            elif seccion_calc == "💰 Precios":
                st.caption("Valor total de contrato de venta")
                unidad = st.radio(
                    "Precio expresado por:",
                    ["Tonelada (Tn)", "Kilo (kg)"],
                    key="calc_unidad",
                    horizontal=True,
                )
                cantidad = st.number_input(
                    f"Cantidad total ({('Tn' if 'Ton' in unidad else 'kg')})",
                    min_value=0.0, value=1.0, step=1.0,
                    key="calc_cantidad",
                )
                precio_unit = st.number_input(
                    f"Precio unitario por {('Tn' if 'Ton' in unidad else 'kg')}",
                    min_value=0.0, value=0.0, step=10.0,
                    key="calc_precio_unit",
                )
                total_contrato = cantidad * precio_unit
                st.success(f"**Total: {total_contrato:,.2f}**")
                # Desglose en ambas unidades si el precio es por Tn
                if "Ton" in unidad and cantidad > 0:
                    st.caption(f"({cantidad * 1000:,.0f} kg × ${precio_unit/1000:,.4f}/kg)")

        # ── Pie de versión ─────────────────────────
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            f"""<div style='text-align:center; color:rgba(255,255,255,0.3); font-size:0.7rem;'>
            v1.0 &nbsp;·&nbsp; {datetime.now().strftime('%d/%m/%Y')}</div>""",
            unsafe_allow_html=True
        )
    return menu


# ─────────────────────────────────────────────
# MÓDULO: DASHBOARD
# ─────────────────────────────────────────────
def modulo_dashboard():
    st.markdown("""
    <div class="modulo-header">
        <div>
            <p class="modulo-titulo">🏠 Dashboard General</p>
            <p class="modulo-subtitulo">Resumen ejecutivo de operaciones — actualizado en tiempo real</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    conn = get_conn()

    # KPIs
    lotes_total    = pd.read_sql("SELECT COUNT(*) as n FROM lotes", conn).iloc[0,0]
    has_total      = pd.read_sql("SELECT COALESCE(SUM(hectareas),0) as n FROM lotes", conn).iloc[0,0]
    ton_alfalfa    = pd.read_sql("SELECT COALESCE(SUM(toneladas),0) as n FROM cosechas", conn).iloc[0,0]
    ton_pellet     = pd.read_sql("SELECT COALESCE(SUM(pellet_producido_kg),0)/1000 as n FROM produccion_pellet", conn).iloc[0,0]

    # Stock pellet
    entradas = pd.read_sql("SELECT COALESCE(SUM(cantidad_kg),0) as n FROM stock_pellet WHERE tipo_movimiento='Entrada'", conn).iloc[0,0]
    salidas  = pd.read_sql("SELECT COALESCE(SUM(cantidad_kg),0) as n FROM stock_pellet WHERE tipo_movimiento='Salida'", conn).iloc[0,0]
    stock_actual = (entradas - salidas) / 1000

    alertas_drone = pd.read_sql("SELECT COUNT(*) as n FROM lotes WHERE alerta_drone IS NOT NULL AND alerta_drone != ''", conn).iloc[0,0]
    analisis_n    = pd.read_sql("SELECT COUNT(*) as n FROM analisis_suelo", conn).iloc[0,0]
    conn.close()

    c1, c2, c3, c4, c5 = st.columns(5)
    kpis = [
        (c1, f"{lotes_total}",    "Lotes Activos",        ""),
        (c2, f"{has_total:.1f}",  "Hectáreas Totales",    " ha"),
        (c3, f"{ton_alfalfa:.1f}","Ton. Alfalfa Cosechada"," t"),
        (c4, f"{ton_pellet:.1f}", "Ton. Pellet Producido", " t"),
        (c5, f"{stock_actual:.1f}","Stock Pellet Actual",  " t"),
    ]
    for col, val, label, unit in kpis:
        with col:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-valor">{val}<span style="font-size:1rem; font-weight:400;">{unit}</span></div>
                <div class="kpi-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("**📋 Últimas Cosechas Registradas**")
        conn2 = get_conn()
        df_cos = pd.read_sql("""
            SELECT c.fecha, l.nombre as lote, c.corte_numero as corte,
                   c.toneladas, c.calidad
            FROM cosechas c JOIN lotes l ON c.lote_id=l.id
            ORDER BY c.fecha DESC LIMIT 8
        """, conn2)
        conn2.close()
        if df_cos.empty:
            st.info("Sin cosechas registradas aún.")
        else:
            st.dataframe(df_cos, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("**⚙️ Últimas Producciones de Pellet**")
        conn3 = get_conn()
        df_pp = pd.read_sql("""
            SELECT fecha, ROUND(materia_prima_kg/1000,2) as MP_ton,
                   ROUND(pellet_producido_kg/1000,2) as Pellet_ton,
                   horas_maquina as horas, operador
            FROM produccion_pellet
            ORDER BY fecha DESC LIMIT 8
        """, conn3)
        conn3.close()
        if df_pp.empty:
            st.info("Sin producciones registradas aún.")
        else:
            st.dataframe(df_pp, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

    if alertas_drone > 0:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f"### 🚨 Alertas Activas de Monitoreo Drone ({alertas_drone})")
        conn4 = get_conn()
        df_al = pd.read_sql("SELECT nombre, hectareas, alerta_drone FROM lotes WHERE alerta_drone IS NOT NULL AND alerta_drone != ''", conn4)
        conn4.close()
        st.dataframe(df_al, use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MÓDULO: CAMPOS DE ALFALFA
# ─────────────────────────────────────────────
def modulo_campos():
    st.markdown("""
    <div class="modulo-header">
        <div>
            <p class="modulo-titulo">🌾 Campos de Alfalfa</p>
            <p class="modulo-subtitulo">Gestión de lotes, monitoreo drone y registro de cosechas</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📋 Lotes", "🌾 Registrar Cosecha", "📊 Historial"])

    # ── TAB 1: Lotes ──────────────────────────
    with tab1:
        col_form, col_lista = st.columns([1, 1.6])

        with col_form:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("#### ➕ Nuevo Lote")
            with st.form("form_lote", clear_on_submit=True):
                nombre      = st.text_input("Nombre del Lote *", placeholder="Ej: Lote Norte A")
                col1, col2 = st.columns(2)
                with col1:
                    hectareas = st.number_input("Hectáreas *", min_value=0.1, step=0.5)
                with col2:
                    variedad  = st.selectbox("Variedad", ["WL-440", "Cuf-101", "Prosementi", "Victoria", "Otra"])
                fecha_siembra = st.date_input("Fecha de Siembra *", value=date.today())
                estado        = st.selectbox("Estado", ["Activo", "En descanso", "Bajo riego", "Cosechado"])
                alerta_drone  = st.text_area("Alerta Drone (si aplica)", placeholder="Ej: Manchas amarillas sector SE, posible déficit hídrico", height=80)
                observaciones = st.text_area("Observaciones", height=60)
                submitted = st.form_submit_button("💾 Guardar Lote", use_container_width=True, type="primary")

            if submitted:
                if not nombre:
                    st.error("El nombre del lote es obligatorio.")
                else:
                    conn = get_conn()
                    conn.execute("""
                        INSERT INTO lotes (nombre, hectareas, fecha_siembra, variedad, estado, alerta_drone, observaciones)
                        VALUES (?,?,?,?,?,?,?)
                    """, (nombre, hectareas, fecha_siembra.isoformat(), variedad, estado, alerta_drone, observaciones))
                    conn.commit()
                    conn.close()
                    st.success(f"✅ Lote '{nombre}' registrado correctamente.")
                    st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        with col_lista:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("#### 🗺️ Listado de Lotes")
            conn = get_conn()
            df_lotes = pd.read_sql("SELECT * FROM lotes ORDER BY created_at DESC", conn)
            conn.close()

            if df_lotes.empty:
                st.info("Aún no hay lotes registrados. Usa el formulario para agregar el primero.")
            else:
                df_show = df_lotes[["nombre","hectareas","variedad","fecha_siembra","estado","alerta_drone"]].copy()
                df_show.columns = ["Lote","Ha","Variedad","Siembra","Estado","Alerta Drone"]
                st.dataframe(df_show, use_container_width=True, hide_index=True, height=380)

                excel_bytes = df_to_excel(df_lotes.drop(columns=["id","created_at"], errors="ignore"), "Lotes de Alfalfa")
                st.download_button(
                    label="📥 Exportar Lotes a Excel",
                    data=excel_bytes,
                    file_name=f"agropellet_lotes_{date.today()}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True,
                )
            st.markdown('</div>', unsafe_allow_html=True)

    # ── TAB 2: Registrar Cosecha ───────────────
    with tab2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        conn = get_conn()
        df_lotes_nombres = pd.read_sql("SELECT id, nombre FROM lotes WHERE estado='Activo' OR estado='Bajo riego'", conn)
        conn.close()

        if df_lotes_nombres.empty:
            st.warning("No hay lotes activos. Registra un lote primero.")
        else:
            st.markdown("#### 🌾 Registrar Nueva Cosecha")
            col_a, col_b = st.columns(2)
            with st.form("form_cosecha", clear_on_submit=True):
                opciones_lotes = {row['nombre']: row['id'] for _, row in df_lotes_nombres.iterrows()}
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    lote_sel = st.selectbox("Lote *", list(opciones_lotes.keys()))
                    lote_id  = opciones_lotes[lote_sel]
                with col_b:
                    fecha_cos = st.date_input("Fecha de Corte *", value=date.today())
                with col_c:
                    corte_num = st.number_input("N° de Corte", min_value=1, max_value=12, value=1)

                col_d, col_e, col_f = st.columns(3)
                with col_d:
                    toneladas = st.number_input("Toneladas Cosechadas *", min_value=0.0, step=0.5)
                with col_e:
                    fardos    = st.number_input("Cantidad de Fardos", min_value=0, step=1)
                with col_f:
                    calidad   = st.selectbox("Calidad", ["Premium", "Estándar", "Segunda", "Descarte"])

                obs_cos = st.text_area("Observaciones", height=60)
                sub_cos = st.form_submit_button("💾 Guardar Cosecha", use_container_width=True, type="primary")

            if sub_cos:
                conn = get_conn()
                conn.execute("""
                    INSERT INTO cosechas (lote_id, fecha, corte_numero, toneladas, fardos, calidad, observaciones)
                    VALUES (?,?,?,?,?,?,?)
                """, (lote_id, fecha_cos.isoformat(), corte_num, toneladas, fardos, calidad, obs_cos))
                conn.execute("UPDATE lotes SET toneladas_cosechadas = toneladas_cosechadas + ? WHERE id=?", (toneladas, lote_id))
                conn.commit()
                conn.close()
                st.success(f"✅ Cosecha registrada: {toneladas} t del {lote_sel} — Corte #{corte_num}.")
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # ── TAB 3: Historial ──────────────────────
    with tab3:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 📊 Historial Completo de Cosechas")
        conn = get_conn()
        df_hist = pd.read_sql("""
            SELECT c.fecha, l.nombre as lote, l.variedad, c.corte_numero,
                   c.toneladas, c.fardos, c.calidad, c.observaciones
            FROM cosechas c JOIN lotes l ON c.lote_id=l.id
            ORDER BY c.fecha DESC
        """, conn)
        conn.close()

        if df_hist.empty:
            st.info("Aún no hay cosechas registradas.")
        else:
            st.dataframe(df_hist, use_container_width=True, hide_index=True)
            excel_bytes = df_to_excel(df_hist, "Historial Cosechas")
            st.download_button(
                label="📥 Exportar Historial a Excel",
                data=excel_bytes,
                file_name=f"agropellet_cosechas_{date.today()}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )
        st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MÓDULO: PLANTA PELLETERA
# ─────────────────────────────────────────────
def modulo_pelletera():
    st.markdown("""
    <div class="modulo-header">
        <div>
            <p class="modulo-titulo">⚙️ Planta Pelletera</p>
            <p class="modulo-subtitulo">Control de producción, insumos y stock para exportación</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["⚙️ Registrar Producción", "📦 Control de Stock", "📊 Reportes"])

    # ── TAB 1: Producción ─────────────────────
    with tab1:
        col_form, col_resumen = st.columns([1, 1.4])

        with col_form:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("#### ➕ Nueva Producción")
            with st.form("form_pellet", clear_on_submit=True):
                col_a, col_b = st.columns(2)
                with col_a:
                    fecha_p = st.date_input("Fecha *", value=date.today())
                with col_b:
                    operador = st.text_input("Operador", placeholder="Nombre del operario")

                lote_origen = st.text_input("Lote de Origen (Alfalfa)", placeholder="Ej: Lote Norte A")

                col_c, col_d = st.columns(2)
                with col_c:
                    mp_kg = st.number_input("Materia Prima Ingresada (kg) *", min_value=0.0, step=100.0)
                with col_d:
                    humedad_mp = st.number_input("Humedad MP (%)", min_value=0.0, max_value=100.0, step=0.5)

                col_e, col_f = st.columns(2)
                with col_e:
                    pellet_kg = st.number_input("Pellet Producido (kg) *", min_value=0.0, step=100.0)
                with col_f:
                    proteina  = st.number_input("Proteína Pellet (%)", min_value=0.0, max_value=50.0, step=0.1)

                horas_maq = st.number_input("Horas de Máquina Pelletera *", min_value=0.0, step=0.5)
                obs_p     = st.text_area("Observaciones", height=60)
                sub_p     = st.form_submit_button("💾 Registrar Producción", use_container_width=True, type="primary")

            if sub_p:
                if mp_kg == 0 or pellet_kg == 0 or horas_maq == 0:
                    st.error("Completa los campos obligatorios (MP, Pellet, Horas).")
                else:
                    conn = get_conn()
                    conn.execute("""
                        INSERT INTO produccion_pellet
                        (fecha, materia_prima_kg, pellet_producido_kg, horas_maquina, lote_origen,
                         humedad_mp, proteina_pellet, operador, observaciones)
                        VALUES (?,?,?,?,?,?,?,?,?)
                    """, (fecha_p.isoformat(), mp_kg, pellet_kg, horas_maq, lote_origen,
                           humedad_mp, proteina, operador, obs_p))
                    # Auto-entrada en stock
                    conn.execute("""
                        INSERT INTO stock_pellet (fecha, tipo_movimiento, cantidad_kg, destino_origen, numero_lote, observaciones)
                        VALUES (?,?,?,?,?,?)
                    """, (fecha_p.isoformat(), "Entrada", pellet_kg, "Producción interna", lote_origen, "Registro automático desde producción"))
                    conn.commit()
                    conn.close()
                    eficiencia = round((pellet_kg / mp_kg) * 100, 1) if mp_kg > 0 else 0
                    st.success(f"✅ Producción registrada. Eficiencia de conversión: {eficiencia}%")
                    st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        with col_resumen:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("#### 📈 Últimas Producciones")
            conn = get_conn()
            df_pp = pd.read_sql("""
                SELECT fecha,
                       ROUND(materia_prima_kg/1000,2) as MP_ton,
                       ROUND(pellet_producido_kg/1000,2) as Pellet_ton,
                       ROUND(pellet_producido_kg*100.0/NULLIF(materia_prima_kg,0),1) as Eficiencia_pct,
                       horas_maquina as Horas,
                       operador
                FROM produccion_pellet ORDER BY fecha DESC LIMIT 15
            """, conn)

            # KPIs rápidos
            totales = pd.read_sql("""
                SELECT COALESCE(SUM(materia_prima_kg)/1000,0) as mp_t,
                       COALESCE(SUM(pellet_producido_kg)/1000,0) as pellet_t,
                       COALESCE(SUM(horas_maquina),0) as horas_t
                FROM produccion_pellet
            """, conn)
            conn.close()

            k1, k2, k3 = st.columns(3)
            with k1:
                st.markdown(f"""<div class="kpi-card">
                    <div class="kpi-valor">{totales.iloc[0,1]:.1f}<span style="font-size:.9rem">t</span></div>
                    <div class="kpi-label">Total Pellet Prod.</div></div>""", unsafe_allow_html=True)
            with k2:
                ef_total = round(totales.iloc[0,1] / totales.iloc[0,0] * 100, 1) if totales.iloc[0,0] > 0 else 0
                st.markdown(f"""<div class="kpi-card acento">
                    <div class="kpi-valor">{ef_total}<span style="font-size:.9rem">%</span></div>
                    <div class="kpi-label">Eficiencia Global</div></div>""", unsafe_allow_html=True)
            with k3:
                st.markdown(f"""<div class="kpi-card">
                    <div class="kpi-valor">{totales.iloc[0,2]:.0f}<span style="font-size:.9rem">h</span></div>
                    <div class="kpi-label">Horas Máquina</div></div>""", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            if not df_pp.empty:
                st.dataframe(df_pp, use_container_width=True, hide_index=True)
            else:
                st.info("Sin producciones registradas.")
            st.markdown('</div>', unsafe_allow_html=True)

    # ── TAB 2: Stock ──────────────────────────
    with tab2:
        col_s1, col_s2 = st.columns([1, 1.4])

        with col_s1:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("#### 📦 Movimiento de Stock")
            with st.form("form_stock", clear_on_submit=True):
                fecha_s  = st.date_input("Fecha *", value=date.today())
                tipo_mov = st.selectbox("Tipo de Movimiento *", ["Salida", "Ajuste", "Devolución"])
                cant_kg  = st.number_input("Cantidad (kg) *", min_value=0.0, step=100.0)
                destino  = st.text_input("Destino / Origen", placeholder="Ej: Puerto Rosario — Exportación")
                nro_lote = st.text_input("N° Lote / Remito")
                obs_s    = st.text_area("Observaciones", height=60)
                sub_s    = st.form_submit_button("💾 Registrar Movimiento", use_container_width=True, type="primary")

            if sub_s:
                conn = get_conn()
                conn.execute("""
                    INSERT INTO stock_pellet (fecha, tipo_movimiento, cantidad_kg, destino_origen, numero_lote, observaciones)
                    VALUES (?,?,?,?,?,?)
                """, (fecha_s.isoformat(), tipo_mov, cant_kg, destino, nro_lote, obs_s))
                conn.commit()
                conn.close()
                st.success("✅ Movimiento de stock registrado.")
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        with col_s2:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            conn = get_conn()
            entradas = pd.read_sql("SELECT COALESCE(SUM(cantidad_kg),0) as n FROM stock_pellet WHERE tipo_movimiento='Entrada'", conn).iloc[0,0]
            salidas  = pd.read_sql("SELECT COALESCE(SUM(cantidad_kg),0) as n FROM stock_pellet WHERE tipo_movimiento='Salida'", conn).iloc[0,0]
            df_stock_hist = pd.read_sql("SELECT fecha, tipo_movimiento, ROUND(cantidad_kg/1000,3) as ton, destino_origen, numero_lote FROM stock_pellet ORDER BY fecha DESC", conn)
            conn.close()

            stock_act = (entradas - salidas) / 1000
            color_stock = "alerta" if stock_act < 5 else ("acento" if stock_act < 20 else "")
            st.markdown(f"""
            <div class="kpi-card {color_stock}" style="margin-bottom:16px;">
                <div class="kpi-valor">{stock_act:.2f}<span style="font-size:.9rem"> t</span></div>
                <div class="kpi-label">📦 Stock Actual de Pellet</div>
            </div>""", unsafe_allow_html=True)

            st.markdown("**Historial de Movimientos**")
            if not df_stock_hist.empty:
                st.dataframe(df_stock_hist, use_container_width=True, hide_index=True, height=300)
                excel_st = df_to_excel(df_stock_hist, "Stock Pellet")
                st.download_button(
                    "📥 Exportar Stock a Excel", excel_st,
                    f"agropellet_stock_{date.today()}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )
            else:
                st.info("Sin movimientos registrados.")
            st.markdown('</div>', unsafe_allow_html=True)

    # ── TAB 3: Reporte completo ────────────────
    with tab3:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 📊 Reporte Completo de Producción")
        conn = get_conn()
        df_rep = pd.read_sql("""
            SELECT fecha, lote_origen, materia_prima_kg, pellet_producido_kg,
                   ROUND(pellet_producido_kg*100.0/NULLIF(materia_prima_kg,0),1) as eficiencia_pct,
                   horas_maquina, humedad_mp, proteina_pellet, operador, observaciones
            FROM produccion_pellet ORDER BY fecha DESC
        """, conn)
        conn.close()

        if not df_rep.empty:
            st.dataframe(df_rep, use_container_width=True, hide_index=True)
            excel_rep = df_to_excel(df_rep, "Produccion Pellet")
            st.download_button(
                "📥 Exportar Reporte de Producción a Excel", excel_rep,
                f"agropellet_produccion_{date.today()}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )
        else:
            st.info("Sin datos de producción registrados.")
        st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MÓDULO: ANÁLISIS DE SUELO
# ─────────────────────────────────────────────
def modulo_suelo():
    st.markdown("""
    <div class="modulo-header">
        <div>
            <p class="modulo-titulo">🔬 Análisis de Suelo</p>
            <p class="modulo-subtitulo">Registro técnico de muestras por lote — N, P, K, pH y Salinidad</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["➕ Nueva Muestra", "📊 Historial y Comparativa"])

    with tab1:
        col_f, col_r = st.columns([1, 1.4])

        with col_f:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("#### 🧪 Registrar Análisis")
            conn = get_conn()
            lotes_list = pd.read_sql("SELECT id, nombre FROM lotes", conn)
            conn.close()

            lotes_opciones = {row['nombre']: row['id'] for _, row in lotes_list.iterrows()}
            lotes_opciones["— Sin lote específico —"] = None

            with st.form("form_suelo", clear_on_submit=True):
                lote_sel_s = st.selectbox("Lote de Muestreo", list(lotes_opciones.keys()))
                lote_id_s  = lotes_opciones[lote_sel_s]

                col_a, col_b = st.columns(2)
                with col_a:
                    fecha_muest = st.date_input("Fecha de Muestreo *", value=date.today())
                with col_b:
                    prof = st.number_input("Profundidad (cm)", min_value=5, max_value=100, value=20)

                laboratorio = st.text_input("Laboratorio Analizador", placeholder="Ej: Lab. AgroSoil Mendoza")

                st.markdown("**Parámetros Nutricionales**")
                col_c, col_d, col_e = st.columns(3)
                with col_c:
                    nitrogeno = st.number_input("Nitrógeno (ppm)", min_value=0.0, step=0.5)
                with col_d:
                    fosforo   = st.number_input("Fósforo (ppm)", min_value=0.0, step=0.5)
                with col_e:
                    potasio   = st.number_input("Potasio (ppm)", min_value=0.0, step=1.0)

                st.markdown("**Parámetros Físico-Químicos**")
                col_f2, col_g, col_h = st.columns(3)
                with col_f2:
                    ph        = st.number_input("pH", min_value=3.0, max_value=10.0, value=7.0, step=0.1)
                with col_g:
                    salinidad = st.number_input("Salinidad (dS/m)", min_value=0.0, step=0.1)
                with col_h:
                    mo        = st.number_input("M.O. (%)", min_value=0.0, step=0.1)

                cond     = st.number_input("Conductividad Eléctrica (μS/cm)", min_value=0.0, step=10.0)
                recom    = st.text_area("Recomendación Agronómica", placeholder="Ej: Aplicar 80 kg/ha de urea. Encalar a pH 6.8", height=80)
                sub_sue  = st.form_submit_button("💾 Guardar Análisis", use_container_width=True, type="primary")

            if sub_sue:
                conn = get_conn()
                conn.execute("""
                    INSERT INTO analisis_suelo
                    (lote_id, lote_nombre, fecha_muestreo, laboratorio, profundidad_cm,
                     nitrogeno, fosforo, potasio, ph, salinidad, materia_organica, conductividad, recomendacion)
                    VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)
                """, (lote_id_s, lote_sel_s if lote_id_s else "Sin lote",
                      fecha_muest.isoformat(), laboratorio, prof,
                      nitrogeno, fosforo, potasio, ph, salinidad, mo, cond, recom))
                conn.commit()
                conn.close()
                st.success("✅ Análisis de suelo guardado correctamente.")
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        with col_r:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("#### 📋 Últimos Análisis Registrados")
            conn = get_conn()
            df_sue = pd.read_sql("""
                SELECT fecha_muestreo, lote_nombre, nitrogeno, fosforo, potasio,
                       ph, salinidad, materia_organica, laboratorio
                FROM analisis_suelo ORDER BY fecha_muestreo DESC LIMIT 10
            """, conn)
            conn.close()

            if df_sue.empty:
                st.info("Sin análisis registrados aún.")
            else:
                st.dataframe(df_sue, use_container_width=True, hide_index=True)

            # Guía de interpretación
            st.markdown("---")
            st.markdown("#### 📖 Guía de Interpretación para Alfalfa")
            st.markdown("""
| Parámetro | Óptimo | Rango Tolerable | Crítico |
|---|---|---|---|
| **pH** | 6.8 – 7.2 | 6.5 – 7.5 | < 6.0 / > 8.0 |
| **N (ppm)** | 30 – 50 | 20 – 70 | < 15 |
| **P (ppm)** | 15 – 25 | 10 – 30 | < 8 |
| **K (ppm)** | 150 – 300 | 100 – 400 | < 80 |
| **Salinidad** | < 2 dS/m | 2 – 4 dS/m | > 4 dS/m |
| **M.O.** | > 2.5% | 1.5 – 2.5% | < 1% |
""")
            st.markdown('</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 📊 Historial Completo de Análisis")
        conn = get_conn()
        df_hist_sue = pd.read_sql("""
            SELECT fecha_muestreo, lote_nombre, profundidad_cm, laboratorio,
                   nitrogeno, fosforo, potasio, ph, salinidad, materia_organica,
                   conductividad, recomendacion
            FROM analisis_suelo ORDER BY fecha_muestreo DESC
        """, conn)
        conn.close()

        if df_hist_sue.empty:
            st.info("Sin análisis registrados.")
        else:
            # Agregar columnas de interpretación para el display
            df_display = df_hist_sue.copy()
            df_display["Estado pH"]       = df_display["ph"].apply(interpretar_ph)
            df_display["Estado Salinidad"]= df_display["salinidad"].apply(interpretar_salinidad)

            st.dataframe(df_display, use_container_width=True, hide_index=True)
            excel_sue = df_to_excel(df_hist_sue, "Analisis de Suelo")
            st.download_button(
                "📥 Exportar Análisis a Excel (.xlsx)", excel_sue,
                f"agropellet_suelo_{date.today()}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )
        st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MÓDULO: CHAT CON IA
# ─────────────────────────────────────────────
SYSTEM_PROMPT = """Eres un Asesor Agrónomo Senior especializado en:
- Cultivo y manejo de Alfalfa (Medicago sativa)
- Nutrición Animal con forrajes y pellets
- Optimización y enmienda de suelos
- Producción de pellets de alfalfa para exportación
- Normas fitosanitarias y aduaneras del agro

Trabajas para la empresa Agropellet S.A., ubicada en Mendoza, Argentina.
Responde siempre en español, de forma técnica pero clara. Cuando das recomendaciones
de fertilización o enmiendas, menciona dosis prácticas y momentos de aplicación.
Si el usuario comparte datos de análisis de suelo, interprétalos con precisión.
Sé conciso pero completo. No repitas saludos en cada mensaje si ya están en el historial."""

def modulo_chat():
    st.markdown("""
    <div class="modulo-header">
        <div>
            <p class="modulo-titulo">💬 Asesor Agronómico IA</p>
            <p class="modulo-subtitulo">Consultas técnicas sobre alfalfa, suelos y producción de pellets — impulsado por Claude</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    api_key = get_config("anthropic_api_key")

    if not api_key:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.warning("⚠️ Para usar el Asesor IA, configurá tu API Key de Anthropic en **⚙️ Configuración**.")
        st.markdown("**¿Cómo obtener tu API Key?**")
        st.markdown("1. Ingresá a [console.anthropic.com](https://console.anthropic.com)")
        st.markdown("2. Creá una cuenta o iniciá sesión")
        st.markdown("3. En **API Keys**, generá una nueva clave")
        st.markdown("4. Pegá la clave en la sección **Configuración** de esta aplicación")
        st.markdown('</div>', unsafe_allow_html=True)
        return

    # Estado de sesión para mensajes
    if "chat_msgs" not in st.session_state:
        st.session_state.chat_msgs = []

    # Área de chat
    st.markdown('<div class="card">', unsafe_allow_html=True)

    if not st.session_state.chat_msgs:
        st.markdown("""
        <div style="text-align:center; padding:40px; color:#888;">
            <div style="font-size:3rem; margin-bottom:12px;">🌾</div>
            <strong style="font-size:1.1rem; color:#2D6A4F;">Asesor Agronómico listo</strong><br>
            <span style="font-size:0.85rem;">Hacé tu consulta técnica sobre alfalfa, suelos o producción de pellets</span>
        </div>
        """, unsafe_allow_html=True)
    else:
        for msg in st.session_state.chat_msgs:
            if msg["role"] == "user":
                st.markdown(f'<div class="chat-label-user">Vos</div><div class="chat-user">{msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-label-bot">🌿 Asesor Agropellet</div><div class="chat-bot">{msg["content"]}</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Input
    col_inp, col_btn = st.columns([5, 1])
    with col_inp:
        user_input = st.text_input(
            "Consulta", label_visibility="collapsed",
            placeholder="Ej: ¿Cuándo aplicar potasio en alfalfa de segundo corte?",
            key="chat_input"
        )
    with col_btn:
        enviar = st.button("Enviar ➤", use_container_width=True, type="primary")

    col_c1, col_c2 = st.columns([1,4])
    with col_c1:
        if st.button("🗑️ Limpiar chat"):
            st.session_state.chat_msgs = []
            st.rerun()

    if enviar and user_input.strip():
        st.session_state.chat_msgs.append({"role": "user", "content": user_input.strip()})

        with st.spinner("🌿 Consultando al Asesor Agronómico..."):
            try:
                import urllib.request
                import json as _json

                messages_payload = [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.chat_msgs
                ]

                payload = _json.dumps({
                    "model": "claude-sonnet-4-6",
                    "max_tokens": 1024,
                    "system": SYSTEM_PROMPT,
                    "messages": messages_payload,
                }).encode("utf-8")

                req = urllib.request.Request(
                    "https://api.anthropic.com/v1/messages",
                    data=payload,
                    headers={
                        "Content-Type":      "application/json",
                        "x-api-key":         api_key,
                        "anthropic-version": "2023-06-01",
                    },
                    method="POST"
                )
                with urllib.request.urlopen(req, timeout=30) as resp:
                    data = _json.loads(resp.read().decode("utf-8"))

                respuesta = data["content"][0]["text"]
                st.session_state.chat_msgs.append({"role": "assistant", "content": respuesta})
                st.rerun()

            except Exception as e:
                err_str = str(e)
                if "401" in err_str or "authentication" in err_str.lower():
                    st.error("❌ API Key inválida. Verificala en Configuración.")
                elif "429" in err_str:
                    st.error("⏳ Límite de requests alcanzado. Esperá un momento e intentá de nuevo.")
                else:
                    st.error(f"❌ Error al conectar: {err_str}")

    # Sugerencias rápidas
    st.markdown("**Consultas frecuentes:**")
    sugerencias = [
        "¿Cuáles son los síntomas de deficiencia de fósforo en alfalfa?",
        "¿A qué pH óptimo debo apuntar para maximizar el rendimiento?",
        "¿Cuántos cortes anuales se recomiendan en Cuyo?",
        "¿Cuáles son las normas de proteína para exportar pellets a China?",
    ]
    cols_sug = st.columns(2)
    for i, sug in enumerate(sugerencias):
        with cols_sug[i % 2]:
            if st.button(f"💡 {sug[:55]}...", key=f"sug_{i}", use_container_width=True):
                st.session_state.chat_msgs.append({"role": "user", "content": sug})
                st.rerun()


# ─────────────────────────────────────────────
# MÓDULO: CONFIGURACIÓN
# ─────────────────────────────────────────────
def modulo_config():
    st.markdown("""
    <div class="modulo-header">
        <div>
            <p class="modulo-titulo">⚙️ Configuración</p>
            <p class="modulo-subtitulo">API Keys, datos de empresa y preferencias del sistema</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 🔑 Configuración de IA")
        st.markdown("Ingresá tu API Key de **Anthropic (Claude)** para activar el Asesor Agronómico.")

        current_key = get_config("anthropic_api_key")
        masked_key  = f"sk-ant-...{current_key[-6:]}" if len(current_key) > 10 else ""

        if masked_key:
            st.success(f"✅ API Key configurada: `{masked_key}`")

        new_key = st.text_input("Nueva API Key de Anthropic", type="password",
                                 placeholder="sk-ant-api03-...")
        if st.button("💾 Guardar API Key", type="primary"):
            if new_key.strip():
                set_config("anthropic_api_key", new_key.strip())
                st.success("✅ API Key guardada correctamente.")
                st.rerun()
            else:
                st.error("Ingresá una clave válida.")

        st.markdown("---")
        st.markdown("""
        **Cómo obtener tu API Key:**
        1. Visitá [console.anthropic.com](https://console.anthropic.com)
        2. Creá o iniciá sesión en tu cuenta
        3. Ir a **Settings → API Keys → Create Key**
        4. Copiá y pegá la clave arriba
        """)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 🏢 Datos de la Empresa")
        empresa_nombre = get_config("empresa_nombre", "Agropellet S.A.")
        empresa_loc    = get_config("empresa_localizacion", "Mendoza, Argentina")
        empresa_ruc    = get_config("empresa_ruc", "")
        empresa_resp   = get_config("empresa_responsable", "")

        n = st.text_input("Nombre de la Empresa",   value=empresa_nombre)
        l = st.text_input("Localización",            value=empresa_loc)
        r = st.text_input("CUIT / RUC",              value=empresa_ruc)
        p = st.text_input("Responsable / Agrónomo",  value=empresa_resp)

        if st.button("💾 Guardar Datos Empresa", type="primary"):
            set_config("empresa_nombre",        n)
            set_config("empresa_localizacion",  l)
            set_config("empresa_ruc",           r)
            set_config("empresa_responsable",   p)
            st.success("✅ Datos de empresa guardados.")

        st.markdown('</div>', unsafe_allow_html=True)

    # Info base de datos
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### 🗄️ Información del Sistema")
    col_i1, col_i2, col_i3 = st.columns(3)
    with col_i1:
        db_size = os.path.getsize(DB_PATH) / 1024 if os.path.exists(DB_PATH) else 0
        st.metric("Base de datos SQLite", f"{db_size:.1f} KB")
    with col_i2:
        conn = get_conn()
        n_lotes = pd.read_sql("SELECT COUNT(*) as n FROM lotes", conn).iloc[0,0]
        st.metric("Lotes registrados", n_lotes)
    with col_i3:
        n_prod = pd.read_sql("SELECT COUNT(*) as n FROM produccion_pellet", conn).iloc[0,0]
        conn.close()
        st.metric("Registros de producción", n_prod)

    st.info(f"📁 Archivo de base de datos: `{os.path.abspath(DB_PATH)}`")
    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
# PUNTO DE ENTRADA PRINCIPAL
# ─────────────────────────────────────────────
def main():
    init_db()
    menu = render_sidebar()

    if   "Dashboard"       in menu: modulo_dashboard()
    elif "Campos"          in menu: modulo_campos()
    elif "Pelletera"       in menu: modulo_pelletera()
    elif "Suelo"           in menu: modulo_suelo()
    elif "IA"              in menu: modulo_chat()
    elif "Configuración"   in menu: modulo_config()


if __name__ == "__main__":
    main()