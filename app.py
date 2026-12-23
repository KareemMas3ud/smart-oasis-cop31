"""
╔══════════════════════════════════════════════════════════════════════════════╗
║          SMART OASIS — AI & IoT Groundwater Management Dashboard           ║
║     BUE COP31 Simulation | Track One: SBSTA | New Valley, Egypt            ║
╚══════════════════════════════════════════════════════════════════════════════╝

Install dependencies:
    pip install streamlit pandas numpy folium streamlit-folium plotly

Run:
    streamlit run app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time
import base64

def get_base64_img(filename):
    try:
        with open(filename, "rb") as f:
            return f"data:image/png;base64,{base64.b64encode(f.read()).decode()}"
    except Exception:
        return ""

# ─── PAGE CONFIG ─────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Smart Oasis | AI-IoT Groundwater Dashboard",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CUSTOM CSS ──────────────────────────────────────────────────────────────

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .stApp {
        background: linear-gradient(135deg, #0a0f1e 0%, #0d1b2a 50%, #0a1628 100%);
        color: #e2e8f0;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1b2a 0%, #0a1628 100%);
        border-right: 1px solid rgba(56,189,248,0.15);
    }
    [data-testid="stSidebar"] * { color: #cbd5e1 !important; }

    /* ── Hide Streamlit right-side chrome (menu, footer), keep left controls (sidebar toggle) ── */
    #MainMenu, footer { visibility: hidden !important; }
    [data-testid="stToolbarActions"] { display: none !important; }

    /* Keep header container transparent so the sidebar collapse control renders cleanly */
    [data-testid="stHeader"] {
        background: transparent !important;
        z-index: 99999 !important;
    }

    /* ── Ensure sidebar collapse/reopen button is always visible & styled for dark theme ── */
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="stSidebarCollapseButton"],
    [data-testid="collapsedControl"],
    button[kind="header"] {
        visibility: visible !important;
        opacity: 1 !important;
        z-index: 999999 !important;
    }
    [data-testid="stSidebarCollapsedControl"] button,
    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="collapsedControl"] button {
        background: rgba(13, 27, 42, 0.9) !important;
        border: 1px solid rgba(56,189,248,0.3) !important;
        color: #38bdf8 !important;
    }

    /* ── Metric cards ── */
    .metric-card {
        background: linear-gradient(135deg, rgba(15,23,42,0.9), rgba(17,27,51,0.9));
        border: 1px solid rgba(56,189,248,0.2);
        border-radius: 16px;
        padding: 20px 24px;
        text-align: center;
        box-shadow: 0 4px 24px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.05);
        backdrop-filter: blur(12px);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        position: relative; overflow: hidden;
    }
    .metric-card::before {
        content: ''; position: absolute; top:0; left:0; right:0; height:2px;
        background: linear-gradient(90deg, transparent, #38bdf8, transparent);
    }
    .metric-card:hover { transform: translateY(-2px); box-shadow: 0 8px 32px rgba(56,189,248,0.15); }
    .metric-value {
        font-size: 2.4rem; font-weight: 800;
        background: linear-gradient(135deg, #38bdf8, #34d399);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text; line-height: 1.1; margin-bottom: 4px;
    }
    .metric-label {
        font-size: 0.75rem; font-weight: 500; text-transform: uppercase;
        letter-spacing: 0.08em; color: #64748b; margin-bottom: 6px;
    }
    .metric-unit { font-size: 0.85rem; color: #94a3b8; font-weight: 400; }
    .metric-delta {
        font-size: 0.75rem; margin-top: 8px; padding: 2px 8px;
        border-radius: 20px; display: inline-block;
    }
    .delta-pos { background: rgba(52,211,153,0.15); color: #34d399; }
    .delta-neg { background: rgba(248,113,113,0.15); color: #f87171; }

    /* ── Status pills ── */
    .status-active {
        background: rgba(52,211,153,0.15); color: #34d399;
        border: 1px solid rgba(52,211,153,0.3); border-radius: 20px;
        padding: 4px 12px; font-size: 0.78rem; font-weight: 600;
        letter-spacing: 0.05em; text-transform: uppercase;
    }
    .status-warning {
        background: rgba(251,191,36,0.15); color: #fbbf24;
        border: 1px solid rgba(251,191,36,0.3); border-radius: 20px;
        padding: 4px 12px; font-size: 0.78rem; font-weight: 600;
        letter-spacing: 0.05em; text-transform: uppercase;
    }

    /* ── Section header ── */
    .section-header {
        font-size: 1rem; font-weight: 700; text-transform: uppercase;
        letter-spacing: 0.1em; color: #38bdf8; margin-bottom: 16px;
        display: flex; align-items: center; gap: 8px;
    }
    .section-header::after {
        content: ''; flex: 1; height: 1px;
        background: linear-gradient(90deg, rgba(56,189,248,0.4), transparent);
    }

    /* ── Pump indicators ── */
    .pump-on {
        animation: pulse-green 2s infinite;
        background: rgba(52,211,153,0.2); color: #34d399;
        border: 2px solid #34d399; border-radius: 12px;
        padding: 12px 20px; font-weight: 700; font-size: 1.1rem; text-align: center;
    }
    .pump-off {
        background: rgba(100,116,139,0.2); color: #64748b;
        border: 2px solid rgba(100,116,139,0.3); border-radius: 12px;
        padding: 12px 20px; font-weight: 700; font-size: 1.1rem; text-align: center;
    }
    @keyframes pulse-green {
        0%,100% { box-shadow: 0 0 0 0 rgba(52,211,153,0.4); }
        50% { box-shadow: 0 0 0 12px rgba(52,211,153,0); }
    }

    /* ── Hero banner ── */
    .hero-banner {
        background: linear-gradient(135deg, rgba(14,165,233,0.1), rgba(52,211,153,0.08));
        border: 1px solid rgba(56,189,248,0.2); border-radius: 20px;
        padding: 28px 36px; margin-bottom: 28px; position: relative; overflow: hidden;
    }
    .hero-banner::before {
        content: ''; position: absolute; top:-50%; left:-50%;
        width:200%; height:200%;
        background: radial-gradient(circle at 30% 50%, rgba(56,189,248,0.05) 0%, transparent 60%);
    }
    .hero-title {
        font-size: 2rem; font-weight: 800;
        background: linear-gradient(135deg, #38bdf8 0%, #34d399 50%, #a78bfa 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text; margin-bottom: 6px; letter-spacing: -0.02em;
    }
    .hero-sub { color: #64748b; font-size: 0.9rem; font-weight: 500; }
    .hero-badge {
        display: inline-block;
        background: linear-gradient(135deg, rgba(56,189,248,0.2), rgba(52,211,153,0.15));
        border: 1px solid rgba(56,189,248,0.3); border-radius: 20px;
        padding: 4px 14px; font-size: 0.75rem; font-weight: 600; color: #38bdf8;
        letter-spacing: 0.06em; text-transform: uppercase; margin-right: 8px; margin-top: 10px;
    }

    /* ── AI Recommendation ── */
    .ai-rec {
        background: linear-gradient(135deg, rgba(167,139,250,0.1), rgba(56,189,248,0.08));
        border: 1px solid rgba(167,139,250,0.25); border-left: 3px solid #a78bfa;
        border-radius: 12px; padding: 16px 20px; margin-top: 12px;
        font-size: 0.875rem; color: #c4b5fd; line-height: 1.6;
    }
    .ai-rec-title {
        font-weight: 700; color: #a78bfa; margin-bottom: 6px;
        font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.08em;
    }

    .sidebar-label {
        font-size: 0.82rem; font-weight: 600; color: #94a3b8;
        text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 4px;
    }

    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #0a0f1e; }
    ::-webkit-scrollbar-thumb { background: rgba(56,189,248,0.3); border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: rgba(56,189,248,0.5); }

    div[data-testid="metric-container"] { background: transparent !important; }
</style>
""", unsafe_allow_html=True)

# ─── CONSTANTS ────────────────────────────────────────────────────────────────

NEW_VALLEY_CENTER = [25.45, 28.98]

# Accurate GIS boundary polygon for New Valley Governorate (Al-Wadi al-Jadid, Egypt)
# Traces SW tripoint (22°N, 25°E), Libya border, northern rim (Matrouh/Bahariya/Giza borders),
# eastern escarpment (Minya, Asyut, Sohag, Qena, Luxor, Aswan borders), and Sudan border (22°N).
NEW_VALLEY_POLYGON = [
    [22.00, 25.00],  # SW corner (Egypt-Libya-Sudan border tripoint)
    [27.75, 25.00],  # NW corner along Libya border (25°E meridian)
    [27.75, 27.50],  # Northern border (south of Matrouh Governorate)
    [28.10, 28.50],  # Northern border (Bahariya Oasis rim)
    [28.30, 29.20],  # Border with Giza
    [28.10, 29.80],  # Border with Minya
    [27.50, 30.20],  # Western escarpment (west of Asyut)
    [26.80, 30.60],  # Western escarpment (west of Sohag)
    [26.00, 31.20],  # Western escarpment (west of Qena/Luxor)
    [25.00, 32.00],  # Western escarpment (west of Edfu/Aswan)
    [24.00, 32.50],  # West of Lake Nasser / Kurkur Oasis
    [23.00, 32.60],  # West of Toshka Lakes
    [22.00, 32.74],  # SE corner at Sudan border (22°N parallel near Lake Nasser)
    [22.00, 25.00],  # South border along 22°N parallel back to SW corner
]

WELL_NODES = [
    {"id": "W-01", "name": "Farafra Deep Well",     "lat": 27.06, "lon": 27.97, "depth_m": 180, "zone": "Farafra"},
    {"id": "W-02", "name": "Dakhla Irrigation Hub", "lat": 25.49, "lon": 28.97, "depth_m": 142, "zone": "Dakhla"},
    {"id": "W-03", "name": "Kharga Central Well",   "lat": 25.44, "lon": 30.55, "depth_m": 165, "zone": "Kharga"},
    {"id": "W-04", "name": "Baris Agricultural Pt", "lat": 24.72, "lon": 30.58, "depth_m": 122, "zone": "Baris"},
    {"id": "W-05", "name": "Mut Oasis Sensor Node", "lat": 25.50, "lon": 28.99, "depth_m": 155, "zone": "Dakhla"},
    {"id": "W-06", "name": "Paris South Field",     "lat": 24.50, "lon": 30.40, "depth_m": 110, "zone": "Paris"},
    {"id": "W-07", "name": "Farafra North Array",   "lat": 27.45, "lon": 27.70, "depth_m": 200, "zone": "Farafra"},
    {"id": "W-08", "name": "Bulaq Solar Station",   "lat": 25.90, "lon": 29.20, "depth_m": 138, "zone": "Bulaq"},
]

NUM_WELLS      = len(WELL_NODES)
MOISTURE_LOWER = 35    # % – AI triggers pump below this
MOISTURE_UPPER = 70    # % – AI shuts pump above this
OPTIMAL_DEPTH  = 150   # m – reference depth for energy normalisation

# Baseline: traditional irrigation running at full capacity, grid-powered, no AI
BASELINE_FLOW_PER_WELL = 480.0   # L/hr per well
BASELINE_POWER_PER_WELL = 3.5    # kW per well at OPTIMAL_DEPTH
EGYPT_EF = 0.516                  # kg CO₂ per kWh (Egypt grid emission factor)

# ─── DETERMINISTIC METRIC ENGINE ─────────────────────────────────────────────
# All five impact metrics are pure functions of the four slider inputs.
# They recalculate completely on every Streamlit render (no caching needed).

def compute_metrics(soil_moisture, well_depth, solar_power, et_rate, auto_mode):
    """
    Returns a dict of all impact metrics derived directly from slider values.
    Every metric is a pure function of all inputs — no hardcoded fallbacks.

    Model:
      • Traditional baseline: fixed-schedule system, ET-adjusted, 100% grid
      • AI system: demand-driven flow; solar covers a fraction equal to solar_frac
    """
    et_mult      = {"Very Low": 0.5, "Low": 0.75, "Moderate": 1.0, "High": 1.4, "Extreme": 1.8}[et_rate]
    depth_factor = well_depth / OPTIMAL_DEPTH    # >1 = deeper = more energy
    solar_frac   = solar_power / 100.0           # 0.0–1.0

    # ── Traditional baseline ──────────────────────────────────────────────────
    # A non-AI system irrigates on a fixed timer scaled by seasonal ET demand.
    # This is the reference point every saving metric is measured against.
    baseline_flow = BASELINE_FLOW_PER_WELL * et_mult   # L/hr per well

    # ── AI pump decision ──────────────────────────────────────────────────────
    pump_on = (
        auto_mode and soil_moisture < MOISTURE_LOWER and solar_power > 20
    ) or (
        not auto_mode and soil_moisture < 30
    )

    # ── AI-optimised flow (L/hr per well) ────────────────────────────────────
    if pump_on:
        # Urgency: how far below the trigger threshold is moisture? (0.05..1.0)
        moisture_urgency = max(0.05, (MOISTURE_LOWER - soil_moisture) / MOISTURE_LOWER)
        # Solar cap: if panels are weak, limit pump duty cycle
        solar_cap = min(1.0, solar_frac + 0.4)
        ai_flow   = baseline_flow * moisture_urgency * solar_cap
        ai_flow   = min(ai_flow, baseline_flow)   # never exceed baseline
    else:
        # Pump correctly held OFF by AI.
        # Model a small residual micro-drip (maintenance / soil-probe flush)
        # that scales with ET demand and inversely with current moisture:
        #   high ET   + low moisture  → more residual needed  (larger fraction)
        #   low ET    + high moisture → near-zero residual     (tiny fraction)
        # This ensures soil_moisture, ET, and solar sliders all visibly move
        # the water and energy metrics even when the main pump is idle.
        moisture_deficit_norm = max(0.01, 1.0 - soil_moisture / 95.0)  # 0.01..~0.89
        residual_frac = et_mult * moisture_deficit_norm * 0.08          # 0.002..~0.13
        ai_flow = baseline_flow * min(residual_frac, 0.12)              # cap at 12 %

    # ── Water metrics ─────────────────────────────────────────────────────────
    # Savings are always vs. the ET-adjusted traditional baseline.
    saved_per_well   = baseline_flow - ai_flow              # L/hr saved, per well
    water_saved_pct  = (saved_per_well / baseline_flow) * 100
    water_saved_m3hr = saved_per_well * NUM_WELLS / 1000.0  # m³/hr across all wells

    # ── Energy metrics ────────────────────────────────────────────────────────
    # Traditional: grid-only, ET-scaled full flow, depth-penalised
    trad_power_kw  = BASELINE_POWER_PER_WELL * depth_factor * NUM_WELLS * et_mult

    # AI system total power demand (proportional to flow reduction vs baseline)
    ai_flow_ratio  = ai_flow / baseline_flow        # 0.0..1.0
    ai_demand_kw   = trad_power_kw * ai_flow_ratio

    # Solar covers exactly solar_frac of whatever the AI system demands.
    # This makes the donut slice ratio track the solar slider 1-to-1.
    solar_supply_kw = ai_demand_kw * solar_frac
    grid_draw_kw    = ai_demand_kw * (1.0 - solar_frac)

    # Grid energy saved vs. running the traditional system purely on grid
    energy_reduced_kwh = max(0.0, trad_power_kw - ai_demand_kw)

    # ── CO₂ offset ───────────────────────────────────────────────────────────
    # Traditional would draw trad_power_kw from the grid.
    # AI draws only grid_draw_kw → difference is the CO₂-free saving.
    grid_saved_kw = max(0.0, trad_power_kw - grid_draw_kw)
    co2_offset_kg = grid_saved_kw * EGYPT_EF

    # ── AI efficiency score ───────────────────────────────────────────────────
    moisture_score = 1.0 - abs(soil_moisture - (MOISTURE_LOWER + MOISTURE_UPPER) / 2) / 50
    efficiency     = min(99.0, max(1.0, (0.6 * moisture_score + 0.4 * solar_frac) * 100))

    return dict(
        pump_on          = pump_on,
        ai_flow          = ai_flow,
        baseline_flow    = baseline_flow,
        water_saved_pct  = water_saved_pct,
        water_saved_m3hr = water_saved_m3hr,
        energy_reduced   = energy_reduced_kwh,
        grid_draw_kw     = grid_draw_kw,
        solar_supply_kw  = solar_supply_kw,
        trad_power_kw    = trad_power_kw,
        co2_offset_kg    = co2_offset_kg,
        efficiency       = efficiency,
        depth_factor     = depth_factor,
        et_mult          = et_mult,
        solar_frac       = solar_frac,
    )

# ─── SESSION STATE — safe pre-seeded history ─────────────────────────────────
# BUG FIX: initialise with 30 real data points so the DataFrame is NEVER empty
# and columns always exist when charts try to access them.

HISTORY_COLS = ["time", "moisture", "consumption", "solar"]
MAX_PTS      = 80
PRESEED_N    = 30

if "tick" not in st.session_state:
    st.session_state.tick = 0

if "history" not in st.session_state:
    np.random.seed(42)
    now0 = datetime.now()
    st.session_state.history = {
        "time":        [now0 - timedelta(seconds=(PRESEED_N - i) * 5) for i in range(PRESEED_N)],
        "moisture":    list(np.clip(np.random.normal(48, 4, PRESEED_N), 10, 95)),
        "consumption": list(np.clip(np.random.normal(180, 30, PRESEED_N), 0, 600)),
        "solar":       list(np.clip(np.random.normal(70, 8, PRESEED_N), 0, 100)),
    }

# ─── SIDEBAR ──────────────────────────────────────────────────────────────────

with st.sidebar:
    logo_side_b64 = get_base64_img("logo.png")
    if logo_side_b64:
        st.markdown(f'<div style="text-align:center;padding:12px 0 4px 0;"><img src="{logo_side_b64}" style="height:80px;width:auto;object-fit:contain;"></div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;padding:8px 0 24px 0;">
        <div style="font-size:2.2rem;">🌿</div>
        <div style="font-size:1.1rem;font-weight:800;color:#38bdf8;letter-spacing:-0.01em;">Smart Oasis</div>
        <div style="font-size:0.72rem;color:#475569;text-transform:uppercase;letter-spacing:0.1em;margin-top:2px;">IoT Control Panel</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🎛️ Environmental Controls")

    st.markdown('<div class="sidebar-label">🌱 Soil Moisture (%)</div>', unsafe_allow_html=True)
    soil_moisture = st.slider("Soil Moisture", 10, 95, 48,
                              help="Volumetric soil water content (%)",
                              label_visibility="collapsed")

    st.markdown('<div class="sidebar-label">💧 Well-Head Depth (m)</div>', unsafe_allow_html=True)
    well_depth = st.slider("Well Depth", 80, 250, 150,
                           help="Static water level depth from surface",
                           label_visibility="collapsed")

    st.markdown('<div class="sidebar-label">☀️ Solar Power Available (%)</div>', unsafe_allow_html=True)
    solar_power = st.slider("Solar Power", 0, 100, 75,
                            help="Real-time solar panel output as % of rated capacity",
                            label_visibility="collapsed")

    st.markdown('<div class="sidebar-label">🌡️ Ambient Temperature (°C)</div>', unsafe_allow_html=True)
    temperature = st.slider("Temperature", 22, 52, 38,
                            help="Current air temperature at field level",
                            label_visibility="collapsed")

    st.markdown('<div class="sidebar-label">💨 Evapotranspiration Rate</div>', unsafe_allow_html=True)
    et_rate = st.select_slider("ET Rate",
                               options=["Very Low", "Low", "Moderate", "High", "Extreme"],
                               value="Moderate", label_visibility="collapsed")

    st.markdown("---")
    st.markdown("### ⚙️ System Settings")

    selected_zone = st.selectbox("Active Zone",
                                 ["All Zones", "Farafra", "Dakhla", "Kharga", "Baris"])

    auto_mode    = st.toggle("🤖 AI Auto-Optimization", value=True)
    show_forecast = st.toggle("📈 Show 6h Forecast", value=True)

    st.markdown("---")
    st.markdown("""
    <div style="text-align:center;padding:12px 0;color:#94a3b8;font-size:0.75rem;line-height:1.6;">
        <b style="color:#38bdf8;font-size:0.85rem;">🏛️ BUE COP31 Simulation</b><br>
        <span style="color:#a78bfa;font-weight:600;">Track One: SBSTA · 2026</span><br>
        <hr style="border:none;border-top:1px solid rgba(56,189,248,0.2);margin:8px 0;">
        <span style="color:#cbd5e1;">Presenter:</span><br>
        <b style="color:#34d399;font-size:0.85rem;">Kareem Moahmmed</b><br>
        <span style="color:#cbd5e1;display:inline-block;margin-top:6px;">Academic Mentors:</span><br>
        <b style="color:#e2e8f0;">Dr. Sarah Hesham</b><br>
        <b style="color:#e2e8f0;">Dr. Roqaya Negm</b>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🔄 Refresh Telemetry", use_container_width=True):
        st.session_state.tick += 1

# ─── COMPUTE ALL METRICS FROM SLIDERS ────────────────────────────────────────
# This is the single source of truth. Every display element reads from `m`.

m = compute_metrics(soil_moisture, well_depth, solar_power, et_rate, auto_mode)
pump_on     = m["pump_on"]
ai_flow     = m["ai_flow"]
now         = datetime.now()

# ─── PRE-COMPUTE SYNCHRONIZED NODE STATES ────────────────────────────────────
# Guarantees that the Map and the Table display the EXACT same moisture,
# flow, voltage, and pump status for every well node.
rng_nodes = np.random.default_rng(seed=int(time.time()) // 5 + st.session_state.tick)
node_states = []
for i, node in enumerate(WELL_NODES):
    nm = float(np.clip(soil_moisture + rng_nodes.normal(0, 6), 10, 95))
    if pump_on:
        is_active = (i == 0) or (nm < MOISTURE_LOWER + 12)
    else:
        is_active = False  # When master system is in Standby, all pumps are OFF
    flow = float(np.clip(ai_flow + rng_nodes.normal(0, 20), 0, 700)) if is_active else float(np.clip(ai_flow * 0.15, 0, 50))
    volt = float(np.clip(solar_power * 4.2 + rng_nodes.normal(0, 10), 0, 450))
    node_states.append({
        "node": node, "moisture": nm, "is_active": is_active, "flow": flow, "volt": volt
    })

# ─── APPEND TO HISTORY ───────────────────────────────────────────────────────
# We append slider-driven values with small noise so the chart feels "live".

rng = np.random.default_rng(seed=None)   # truly random each frame

st.session_state.history["time"].append(now)
st.session_state.history["moisture"].append(
    float(np.clip(soil_moisture + rng.normal(0, 1.5), 10, 95)))
st.session_state.history["consumption"].append(
    float(np.clip(ai_flow + rng.normal(0, 12), 0, 700)))
st.session_state.history["solar"].append(
    float(np.clip(solar_power + rng.normal(0, 2), 0, 100)))

# Trim to window
for col in HISTORY_COLS:
    st.session_state.history[col] = st.session_state.history[col][-MAX_PTS:]

# Build DataFrame — always has all four columns since history is pre-seeded
df = pd.DataFrame(st.session_state.history)

# ─── FORECAST ────────────────────────────────────────────────────────────────

def generate_forecast(last_val, periods=12, dt_min=30, trend=0, noise=2):
    t = [now + timedelta(minutes=i * dt_min) for i in range(1, periods + 1)]
    v = [float(np.clip(last_val + trend * i + rng.normal(0, noise), 0, 100)) for i in range(periods)]
    return pd.DataFrame({"time": t, "value": v})

forecast_moisture = generate_forecast(
    df["moisture"].iloc[-1],
    trend=0.4 if pump_on else -0.6,
    noise=2,
)

# ─── LOGOS & ACADEMIC CREDITS HEADER ─────────────────────────────────────────
logo1_b64 = get_base64_img("logo.png")
logo2_b64 = get_base64_img("msedge_16FQ8Pxt3e-removebg-preview.png")

if logo1_b64 or logo2_b64:
    st.markdown(f"""
    <div style="display:flex;justify-content:space-between;align-items:center;padding:4px 12px 16px 12px;width:100%;">
        <div>
            {f'<img src="{logo1_b64}" style="height:90px;width:auto;object-fit:contain;filter:drop-shadow(0 4px 10px rgba(0,0,0,0.3));">' if logo1_b64 else ''}
        </div>
        <div>
            {f'<img src="{logo2_b64}" style="height:90px;width:auto;object-fit:contain;filter:drop-shadow(0 4px 10px rgba(0,0,0,0.3));">' if logo2_b64 else ''}
        </div>
    </div>
    """, unsafe_allow_html=True)

# ─── HERO BANNER ─────────────────────────────────────────────────────────────

st.markdown(f"""
<div class="hero-banner">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:16px;">
    <div>
      <div class="hero-title">🌿 Smart Oasis — AI & IoT Groundwater Dashboard</div>
      <div class="hero-sub">New Valley Governorate, Egypt · Live Simulation Feed · {now.strftime("%d %B %Y, %H:%M:%S")}</div>
      <div style="margin-top:10px;margin-bottom:14px;">
        <span class="hero-badge">🏛️ BUE COP31</span>
        <span class="hero-badge">🌍 SBSTA Track 1</span>
        <span class="hero-badge">🤖 AI-Optimized</span>
        <span class="hero-badge">☀️ Solar-Powered</span>
      </div>
      <div style="font-size:0.82rem;color:#cbd5e1;background:rgba(15,23,42,0.7);border:1px solid rgba(56,189,248,0.25);border-radius:10px;padding:10px 14px;line-height:1.6;display:inline-block;">
        <span style="color:#38bdf8;font-weight:700;">👤 Presenter:</span> <b style="color:#34d399;font-size:0.9rem;">Kareem Moahmmed</b> &nbsp;·&nbsp; 
        <span style="color:#a78bfa;font-weight:700;">🎓 Academic Mentors:</span> <b style="color:#e2e8f0;">Dr. Sarah Hesham</b> & <b style="color:#e2e8f0;">Dr. Roqaya Negm</b>
      </div>
    </div>
    <div style="text-align:right;">
      <div style="font-size:0.75rem;color:#475569;text-transform:uppercase;letter-spacing:0.08em;">System Status</div>
      <div class="{'status-active' if pump_on else 'status-warning'}" style="margin-top:6px;">
        {'🟢 PUMP ACTIVE' if pump_on else '🟡 STANDBY MODE'}
      </div>
      <div style="font-size:0.72rem;color:#334155;margin-top:8px;">
        AI Mode: {'Enabled ✓' if auto_mode else 'Manual ⚠'}
      </div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── IMPACT METRICS BAR ───────────────────────────────────────────────────────
# Every value here is read from `m` — purely driven by slider inputs.

st.markdown('<div class="section-header">📊 Real-Time Impact Metrics</div>', unsafe_allow_html=True)

daily_m3   = m["water_saved_m3hr"] * 24
yearly_kg  = m["co2_offset_kg"] * 24 * 365

c1, c2, c3, c4, c5 = st.columns(5)

with c1:
    st.markdown(f"""
    <div class="metric-card">
      <div class="metric-label">💧 Water Conserved</div>
      <div class="metric-value">{m['water_saved_pct']:.1f}<span style="font-size:1.2rem;">%</span></div>
      <div class="metric-unit">vs. Traditional Irrigation</div>
      <div class="metric-delta delta-pos">↓ {m['water_saved_m3hr']:.2f} m³/hr saved</div>
    </div>""", unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="metric-card">
      <div class="metric-label">🏊 Volume Saved</div>
      <div class="metric-value">{daily_m3:.1f}<span style="font-size:1.2rem;">m³</span></div>
      <div class="metric-unit">Daily Across All Wells</div>
      <div class="metric-delta delta-pos">↑ {daily_m3*365/1000:.2f} km³/yr projected</div>
    </div>""", unsafe_allow_html=True)

with c3:
    delta_cls = "delta-pos" if m["energy_reduced"] > 0 else "delta-neg"
    delta_txt = f"↓ Grid draw: {m['grid_draw_kw']:.2f} kW" if m["energy_reduced"] > 0 else "⚠ Grid dependent"
    st.markdown(f"""
    <div class="metric-card">
      <div class="metric-label">⚡ Grid Energy Reduced</div>
      <div class="metric-value">{m['energy_reduced']:.2f}<span style="font-size:1.2rem;">kWh</span></div>
      <div class="metric-unit">Solar: {solar_power}% · Depth: {well_depth}m</div>
      <div class="metric-delta {delta_cls}">{delta_txt}</div>
    </div>""", unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="metric-card">
      <div class="metric-label">🌍 CO₂ Offset</div>
      <div class="metric-value">{m['co2_offset_kg']:.2f}<span style="font-size:1.2rem;"> kg</span></div>
      <div class="metric-unit">CO₂e per hour · EF = 0.516</div>
      <div class="metric-delta delta-pos">≈ {yearly_kg:.0f} kgCO₂e/year</div>
    </div>""", unsafe_allow_html=True)

with c5:
    eff_cls = "delta-pos" if m["efficiency"] > 60 else "delta-neg"
    eff_txt = "✓ Optimal range" if m["efficiency"] > 60 else "⚠ Recalibrating"
    st.markdown(f"""
    <div class="metric-card">
      <div class="metric-label">🤖 AI Efficiency Score</div>
      <div class="metric-value">{m['efficiency']:.0f}<span style="font-size:1.2rem;">%</span></div>
      <div class="metric-unit">System Optimization Index</div>
      <div class="metric-delta {eff_cls}">{eff_txt}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─── MAP + TELEMETRY ─────────────────────────────────────────────────────────

map_col, telem_col = st.columns([1.1, 0.9], gap="large")

# ── MAP ──────────────────────────────────────────────────────────────────────
with map_col:
    st.markdown('<div class="section-header">🗺️ Live Field Map — New Valley Governorate</div>',
                unsafe_allow_html=True)

    fmap = folium.Map(location=NEW_VALLEY_CENTER, zoom_start=7,
                      tiles=None, prefer_canvas=True)

    folium.TileLayer(
        tiles="https://services.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}",
        attr="&copy; Esri",
        name="Esri Dark Gray Base",
        max_zoom=16,
    ).add_to(fmap)

    folium.TileLayer(
        tiles="https://services.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Reference/MapServer/tile/{z}/{y}/{x}",
        attr="Esri",
        name="Esri Dark Gray Labels",
        overlay=True,
        max_zoom=16,
    ).add_to(fmap)

    folium.Polygon(
        locations=NEW_VALLEY_POLYGON,
        color="#38bdf8", weight=2, fill=True,
        fill_color="#38bdf8", fill_opacity=0.06,
        tooltip="🗺️ New Valley Governorate (Al-Wadi al-Jadid)"
    ).add_to(fmap)

    for state in node_states:
        node = state["node"]
        is_active = state["is_active"]
        node_moisture = state["moisture"]

        if is_active:
            color, status_txt = "#f87171", "🔴 Pump Active"
        elif node_moisture < 40:
            color, status_txt = "#fbbf24", "🟡 Low Moisture"
        else:
            color, status_txt = "#34d399", "🟢 Optimal"

        folium.CircleMarker(
            [node["lat"], node["lon"]], radius=18,
            color=color, fill=True, fill_color=color, fill_opacity=0.12, weight=1,
        ).add_to(fmap)

        folium.CircleMarker(
            [node["lat"], node["lon"]], radius=10,
            color=color, fill=True, fill_color=color, fill_opacity=0.7, weight=2,
            popup=folium.Popup(
                f"""<div style="font-family:Inter,sans-serif;min-width:200px;
                     background:#0f172a;color:#e2e8f0;border-radius:10px;padding:14px;">
                     <b style="color:#38bdf8;font-size:14px;">{node['name']}</b><br>
                     <hr style="border:none;border-top:1px solid #1e3a5f;margin:8px 0;">
                     <b>ID:</b> {node['id']}<br><b>Zone:</b> {node['zone']}<br>
                     <b>Depth:</b> {node['depth_m']} m<br>
                     <b>Moisture:</b> {node_moisture:.1f}%<br>
                     <b>Status:</b> {status_txt}</div>""",
                max_width=260
            ),
            tooltip=folium.Tooltip(
                f"<b>{node['name']}</b><br>{status_txt} · Soil: {node_moisture:.0f}%",
                style="font-family:Inter;background:#0f172a;color:#e2e8f0;"
                      "border:1px solid #38bdf8;border-radius:6px;padding:6px 10px;"
            )
        ).add_to(fmap)

        folium.Marker(
            [node["lat"] + 0.15, node["lon"]],
            icon=folium.DivIcon(
                html=f'<div style="font-family:Inter;font-size:10px;font-weight:700;'
                     f'color:{color};background:rgba(15,23,42,0.85);'
                     f'border:1px solid {color};border-radius:4px;'
                     f'padding:2px 6px;white-space:nowrap;">{node["id"]}</div>',
                icon_size=(50, 20), icon_anchor=(25, 10),
            )
        ).add_to(fmap)

    fmap.get_root().html.add_child(folium.Element("""
    <div style="position:fixed;bottom:28px;left:14px;z-index:1000;
         background:rgba(15,23,42,0.92);border:1px solid rgba(56,189,248,0.3);
         border-radius:10px;padding:10px 14px;font-family:Inter,sans-serif;
         font-size:12px;color:#e2e8f0;">
      <b style="color:#38bdf8;">📍 Node Status</b><br>
      <span style="color:#34d399;">● Optimal</span>&nbsp;&nbsp;
      <span style="color:#fbbf24;">● Low Moisture</span>&nbsp;&nbsp;
      <span style="color:#f87171;">● Pump Active</span>
    </div>"""))

    st_folium(fmap, width=None, height=480, returned_objects=[])

# ── TELEMETRY ────────────────────────────────────────────────────────────────
with telem_col:
    st.markdown('<div class="section-header">📡 Live Telemetry & AI Engine</div>',
                unsafe_allow_html=True)

    if pump_on:
        st.markdown("""
        <div class="pump-on">
          💧 PUMP STATUS: <span style="font-size:1.3rem;">ACTIVE</span><br>
          <span style="font-size:0.8rem;font-weight:400;opacity:0.8;">AI trigger: Soil moisture below threshold</span>
        </div>""", unsafe_allow_html=True)
    else:
        if soil_moisture >= MOISTURE_LOWER:
            reason = "Moisture adequate · AI holds pump"
        elif solar_power <= 20:
            reason = "Insufficient solar power"
        else:
            reason = "Manual override active"
        st.markdown(f"""
        <div class="pump-off">
          ⏸ PUMP STATUS: <span style="font-size:1.3rem;">STANDBY</span><br>
          <span style="font-size:0.8rem;font-weight:400;opacity:0.6;">{reason}</span>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    km1, km2, km3 = st.columns(3)
    with km1:
        icon = "🟢" if soil_moisture >= MOISTURE_LOWER else "🔴"
        st.metric(f"{icon} Soil Moisture", f"{soil_moisture}%",
                  delta=f"{soil_moisture - MOISTURE_LOWER:+.0f}% vs threshold")
    with km2:
        st.metric("⚡ Solar Output", f"{solar_power}%",
                  delta="✓ Sufficient" if solar_power > 30 else "⚠ Low")
    with km3:
        st.metric("💦 Flow Rate", f"{ai_flow:.0f} L/hr",
                  delta=f"Depth: {well_depth}m")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── BUG FIX: always safe to access df columns — history is pre-seeded ──

    # Soil moisture chart
    fig_moist = go.Figure()
    fig_moist.add_trace(go.Scatter(
        x=df["time"], y=df["moisture"],
        name="Soil Moisture",
        line=dict(color="#38bdf8", width=2.5, shape="spline"),
        fill="tozeroy", fillcolor="rgba(56,189,248,0.08)",
        hovertemplate="%{y:.1f}%<extra>Moisture</extra>"
    ))
    if show_forecast:
        fig_moist.add_trace(go.Scatter(
            x=forecast_moisture["time"], y=forecast_moisture["value"],
            name="Forecast",
            line=dict(color="#a78bfa", width=1.5, dash="dot", shape="spline"),
            hovertemplate="%{y:.1f}%<extra>Forecast</extra>"
        ))
    fig_moist.add_hline(y=MOISTURE_LOWER, line_dash="dash", line_color="#f87171",
                        line_width=1.2, annotation_text=f"Pump ON < {MOISTURE_LOWER}%",
                        annotation_font_color="#f87171", annotation_font_size=10)
    fig_moist.add_hline(y=MOISTURE_UPPER, line_dash="dash", line_color="#34d399",
                        line_width=1.2, annotation_text=f"Pump OFF > {MOISTURE_UPPER}%",
                        annotation_font_color="#34d399", annotation_font_size=10)
    fig_moist.update_layout(
        title=dict(text="🌱 Soil Moisture Trend (Volumetric %)", font=dict(color="#94a3b8", size=12)),
        xaxis=dict(showgrid=False, color="#475569", tickfont=dict(size=10)),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.04)", color="#475569",
                   range=[0, 105], tickfont=dict(size=10)),
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(15,23,42,0.6)",
        font=dict(family="Inter", color="#94a3b8"),
        margin=dict(l=10, r=10, t=35, b=10), height=200,
        legend=dict(font=dict(size=10), bgcolor="rgba(0,0,0,0)"),
        hovermode="x unified"
    )
    st.plotly_chart(fig_moist, use_container_width=True, config={"displayModeBar": False})

    # Water consumption + solar chart
    fig_combo = go.Figure()
    fig_combo.add_trace(go.Bar(
        x=df["time"], y=df["consumption"],
        name="Water Flow (L/hr)",
        marker_color="rgba(56,189,248,0.6)",
        marker_line_color="#38bdf8", marker_line_width=0.5,
        hovertemplate="%{y:.0f} L/hr<extra>Flow Rate</extra>"
    ))
    fig_combo.add_trace(go.Scatter(
        x=df["time"], y=df["solar"],
        name="Solar Output (%)", yaxis="y2",
        line=dict(color="#fbbf24", width=2, shape="spline"),
        hovertemplate="%{y:.1f}%<extra>Solar</extra>"
    ))
    fig_combo.update_layout(
        title=dict(text="⚡ Water Consumption & Solar Output", font=dict(color="#94a3b8", size=12)),
        xaxis=dict(showgrid=False, color="#475569", tickfont=dict(size=10)),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.04)", color="#38bdf8",
                   title=dict(text="L/hr", font=dict(size=10)), tickfont=dict(size=10)),
        yaxis2=dict(overlaying="y", side="right", color="#fbbf24",
                    title=dict(text="Solar %", font=dict(size=10)), range=[0, 110],
                    tickfont=dict(size=10)),
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(15,23,42,0.6)",
        font=dict(family="Inter", color="#94a3b8"),
        margin=dict(l=10, r=40, t=35, b=10), height=200,
        legend=dict(font=dict(size=10), bgcolor="rgba(0,0,0,0)", orientation="h", y=1.15),
        hovermode="x unified", barmode="overlay"
    )
    st.plotly_chart(fig_combo, use_container_width=True, config={"displayModeBar": False})

    # AI Recommendation box
    if soil_moisture < MOISTURE_LOWER:
        rec = (f"⚡ Critical moisture deficit ({soil_moisture}% < {MOISTURE_LOWER}% threshold). "
               f"Pump cycle initiated. Solar at {solar_power}% — "
               f"{'sufficient for solar-only.' if solar_power > 40 else 'supplementing with grid minimum.'}")
    elif soil_moisture > MOISTURE_UPPER:
        rec = (f"✅ Moisture at {soil_moisture}% exceeds ceiling ({MOISTURE_UPPER}%). Pump held offline. "
               f"ET rate: {et_rate}. Next window in ~4h or when moisture drops below {MOISTURE_LOWER}%.")
    else:
        rec = (f"🔄 Moisture within band ({MOISTURE_LOWER}–{MOISTURE_UPPER}%). "
               f"AI monitoring ET={et_rate}, depth={well_depth}m, solar={solar_power}%. "
               f"Pre-emptive pump window: dawn peak-solar period.")

    st.markdown(f"""
    <div class="ai-rec">
      <div class="ai-rec-title">🤖 AI Recommendation Engine</div>
      {rec}
    </div>""", unsafe_allow_html=True)

# ─── SYSTEM ANALYTICS ROW ────────────────────────────────────────────────────

st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="section-header">📈 System Analytics</div>', unsafe_allow_html=True)

gauge_col, table_col, donut_col = st.columns([0.8, 1.4, 0.8])

# Soil moisture gauge
with gauge_col:
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=soil_moisture,
        delta={"reference": MOISTURE_LOWER,
               "increasing": {"color": "#34d399"}, "decreasing": {"color": "#f87171"}},
        title={"text": "Soil Moisture<br><span style='font-size:0.75em;color:#64748b'>Volumetric (%)</span>",
               "font": {"color": "#94a3b8", "size": 14}},
        number={"suffix": "%", "font": {"color": "#38bdf8", "size": 28}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#475569", "tickfont": {"size": 9}},
            "bar": {"color": "#38bdf8", "thickness": 0.25},
            "bgcolor": "rgba(15,23,42,0)", "borderwidth": 0,
            "steps": [
                {"range": [0, MOISTURE_LOWER],              "color": "rgba(248,113,113,0.25)"},
                {"range": [MOISTURE_LOWER, MOISTURE_UPPER], "color": "rgba(251,191,36,0.15)"},
                {"range": [MOISTURE_UPPER, 100],            "color": "rgba(52,211,153,0.2)"},
            ],
            "threshold": {"line": {"color": "#f87171", "width": 3},
                          "thickness": 0.8, "value": MOISTURE_LOWER}
        }
    ))
    fig_gauge.update_layout(
        paper_bgcolor="rgba(15,23,42,0.6)", font=dict(family="Inter"),
        margin=dict(l=20, r=20, t=20, b=10), height=260
    )
    st.plotly_chart(fig_gauge, use_container_width=True, config={"displayModeBar": False})

# Well node table
with table_col:
    st.markdown("**🛢️ Well Node Status Dashboard**")
    rows = []
    for state in node_states:
        node = state["node"]
        if selected_zone != "All Zones" and node["zone"] != selected_zone:
            continue
        is_pump = state["is_active"]
        rows.append({
            "ID": node["id"], "Name": node["name"], "Zone": node["zone"],
            "Moisture %": f"{state['moisture']:.0f}%", "Flow L/hr": f"{state['flow']:.0f}",
            "Depth m": node["depth_m"],
            "Pump": "🟢 ON" if is_pump else "⚫ OFF",
            "Solar V": f"{state['volt']:.0f}V",
        })
    if rows:
        st.dataframe(pd.DataFrame(rows), use_container_width=True, height=240, hide_index=True)
    else:
        st.info("No nodes match the selected zone filter.")

# Energy mix donut
with donut_col:
    solar_kwh = m["solar_supply_kw"]
    grid_kwh  = m["grid_draw_kw"]
    total_kwh = solar_kwh + grid_kwh if (solar_kwh + grid_kwh) > 0 else 0.01

    fig_donut = go.Figure(data=[go.Pie(
        labels=["☀️ Solar", "🔌 Grid"],
        values=[solar_kwh, grid_kwh],
        hole=0.62,
        marker=dict(colors=["#fbbf24", "#475569"], line=dict(color="#0a0f1e", width=2)),
        textinfo="label+percent",
        textfont=dict(size=11, color="#e2e8f0", family="Inter"),
        hovertemplate="<b>%{label}</b><br>%{value:.2f} kW<extra></extra>"
    )])
    fig_donut.update_layout(
        title=dict(
            text="⚡ Energy Mix<br><span style='font-size:0.75em;color:#64748b'>Live kW (All Wells)</span>",
            font=dict(color="#94a3b8", size=13), x=0.5, xanchor="center"
        ),
        paper_bgcolor="rgba(15,23,42,0.6)", font=dict(family="Inter"),
        margin=dict(l=10, r=10, t=50, b=10), height=260, showlegend=False,
        annotations=[dict(
            text=f"<b>{solar_kwh:.1f}</b><br><span style='font-size:0.8em;'>kW Solar</span>",
            x=0.5, y=0.5, font=dict(size=14, color="#fbbf24", family="Inter"),
            showarrow=False
        )]
    )
    st.plotly_chart(fig_donut, use_container_width=True, config={"displayModeBar": False})

# ─── FOOTER ───────────────────────────────────────────────────────────────────

st.markdown("---")
st.markdown("""
<div style="text-align:center;padding:20px 0 10px;color:#1e3a5f;
            font-size:0.78rem;font-family:Inter,sans-serif;">
  <span style="color:#334155;">🌿 Smart Oasis</span> · AI & IoT Groundwater Management ·
  <span style="color:#334155;">BUE COP31 Simulation 2026</span> · Track One: SBSTA ·
  New Valley Governorate, Egypt<br>
  <span style="color:#1e293b;font-size:0.7rem;">
    Powered by Streamlit · Folium · Plotly · NumPy · Pandas
  </span>
</div>
""", unsafe_allow_html=True)

# ── Optional live auto-refresh (uncomment for kiosk/demo mode) ───────────────
# time.sleep(3)
# st.rerun()
