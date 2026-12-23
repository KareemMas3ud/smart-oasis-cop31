# Smart Oasis — AI & IoT Groundwater Management Dashboard

Interactive climate-tech simulation dashboard modeling solar-first AI pump optimization, groundwater conservation, and CO₂ offset across Egypt's New Valley Governorate.

Developed for the **BUE COP31 Simulation (2026)** · **Track One: SBSTA** (Subsidiary Body for Scientific and Technological Advice) · **New Valley Governorate (Al-Wadi al-Jadid), Egypt**.

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit%20Cloud-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://smart-oasis-cop31.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Interactive%20App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Folium](https://img.shields.io/badge/Folium-GIS%20Mapping-77B829?style=for-the-badge&logo=leaflet&logoColor=white)](https://python-visualization.github.io/folium/)
[![Plotly](https://img.shields.io/badge/Plotly-Telemetry%20%26%20Analytics-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/python/)

![Smart Oasis — AI & IoT Groundwater Dashboard Showcase](docs/assets/smart-oasis-cop31-showcase-16x9.png)

> **Live Deployment:** [https://smart-oasis-cop31.streamlit.app/](https://smart-oasis-cop31.streamlit.app/)

---

## Overview

**Smart Oasis** is a deterministic, interactive simulation dashboard built to demonstrate how AI-guided irrigation control and solar-powered IoT well telemetry can reduce non-renewable aquifer extraction and grid electricity dependency in arid agricultural regions.

Rather than streaming from physical field hardware, `app.py` simulates an integrated network of **8 groundwater well nodes** (`W-01`–`W-08` across Farafra, Dakhla, Kharga, Baris, Paris, and Bulaq) using a pure-function metric engine, pre-seeded 30-point session telemetry history with stochastic variation, and synchronized per-node simulation states. Every impact metric, map indicator, pump decision, and analytics chart recalculates dynamically as you adjust field conditions in the sidebar.

---

## Key Features

- **Environmental Controls & Simulation Presets (Sidebar):**
  - Interactive sliders for **Soil Moisture** (`10–95%`), **Well-Head Depth** (`80–250 m`), **Solar Power Available** (`0–100%`), **Ambient Temperature** (`22–52 °C`), and **Evapotranspiration (ET) Rate** (`Very Low` to `Extreme`, `0.5×–1.8×` demand multiplier).
  - **Active Zone** filter (`All Zones`, `Farafra`, `Dakhla`, `Kharga`, `Baris`), **AI Auto-Optimization** toggle, **6h Forecast** toggle, and manual **Refresh Telemetry** trigger.
- **Deterministic AI Pump Optimization Logic:**
  - In **AI Auto-Optimization** mode, pumping activates automatically when volumetric soil moisture drops below **`35%`** and solar availability exceeds **`20%`**, holds offline within the optimal band or above **`70%`**, and scales discharge flow by moisture urgency and solar capacity (with a small residual micro-drip modeled when idle).
  - Switching off AI mode enters **Manual** override (`< 30%` trigger).
- **Real-Time Impact Metrics (vs. Traditional Fixed-Schedule Baseline):**
  - Benchmarked against a grid-only traditional irrigation baseline (`480 L/hr` and `3.5 kW` per well at `150 m` reference depth, scaled by ET demand):
  - **Water Conserved (`%` & `m³/hr` saved)** and **Volume Saved (`m³/day` across all 8 wells)** with annualized projection.
  - **Grid Energy Reduced (`kWh`)** accounting for static well-head depth normalization and solar supply fraction.
  - **CO₂ Offset (`kg CO₂e/hr` & annual projection)** calibrated to Egypt's grid emission factor (**`0.516 kg CO₂/kWh`**).
  - **AI Efficiency Score (`%`)** combining moisture-band alignment and solar utilization.
- **Interactive New Valley GIS Field Map:**
  - Keyless **Esri World Dark Gray Base & Reference** Folium map outlining the **New Valley Governorate (Al-Wadi al-Jadid)** GIS boundary polygon and all 8 synchronized well nodes with color-coded status markers (`Optimal`, `Low Moisture`, `Pump Active`), hover tooltips, detail popups, and a floating legend.
- **Live Telemetry, Forecasting & System Analytics:**
  - **Soil Moisture Trend** Plotly spline with optional 6-hour trend-projected forecast and `Pump ON < 35%` / `Pump OFF > 70%` threshold bands.
  - **Water Consumption & Solar Output** dual-axis bar + spline combo chart and a contextual **AI Recommendation Engine** status panel.
  - **System Analytics Suite:** Volumetric Soil Moisture Gauge, synchronized & zone-filterable **Well Node Status Dashboard** (`ID`, `Name`, `Zone`, `Moisture %`, `Flow L/hr`, `Depth m`, `Pump`, `Solar V`), and live **Solar vs. Grid Energy Mix** donut chart.

---

## Screenshots Gallery

### Dashboard Overview & Real-Time Impact KPIs
Default Standby state (`Soil Moisture: 48%`, `Well-Head Depth: 150 m`, `Solar Power: 75%`, `ET Rate: Moderate`) showing the BUE & COP31 header, Environmental Controls sidebar, System Status pill (`STANDBY MODE`), and all five Real-Time Impact Metric cards (`96.0%` water conserved, `88.5 m³/day` saved, `26.89 kWh` grid energy reduced, `14.31 kg/hr` CO₂ offset, `85%` AI efficiency score).

![Dashboard Overview and Real-Time Impact KPIs](docs/screenshots/dashboard-overview.png)

### Interactive GIS Field Map & Live Telemetry / AI Engine
Keyless Esri World Dark Gray map of New Valley Governorate displaying the cyan regional boundary, 8 synchronized well nodes (`W-01`–`W-08`), and floating status legend paired with the Live Telemetry & AI Engine panel (`PUMP STATUS: STANDBY`, `19 L/hr`, Soil Moisture Trend with 6-hour forecast, Water Consumption & Solar Output combo chart, and AI Recommendation Engine).

![Interactive GIS Field Map and AI Engine](docs/screenshots/gis-field-map-and-ai-engine.png)

### System Analytics — Gauges, Telemetry & Energy Mix
Bottom analytics view pairing the contextual AI Recommendation Engine with the Volumetric Soil Moisture Gauge (`48%`, `+13%` above trigger threshold), synchronized Well Node Status Dashboard, and live Solar vs. Grid Energy Mix donut chart (`0.8 kW Solar` · `75% Solar / 25% Grid`).

![System Analytics Gauges and Energy Mix](docs/screenshots/system-analytics.png)

### Interactive Preset — AI Active Pumping Triggered
Lowering Soil Moisture to `22%` (`< 35%` threshold) under `High` evapotranspiration automatically flips the dashboard to **`PUMP ACTIVE`**, recalculating all five KPIs (`62.9%` water conserved, `81.1 m³/day` saved, `24.64 kWh` grid energy reduced, `18.35 kg/hr` CO₂ offset), illuminating red active well nodes on the GIS map, and activating the pulsing green `PUMP STATUS: ACTIVE` banner.

![AI Active Pumping Control Preset](docs/screenshots/ai-active-pumping-preset.png)

### Well Node Status Dashboard (Full 8-Column Active View)
Full-width analytics view in Active Pumping mode (`Soil Moisture: 22%`, `ET Rate: High`) showcasing all 8 synchronized telemetry columns (`ID`, `Name`, `Zone`, `Moisture %`, `Flow L/hr`, `Depth m`, `Pump: ON`, `Solar V`) alongside the deficit-zone Soil Moisture Gauge (`22%`, `-13%`), live **`10.9 kW Solar`** Energy Mix donut, and critical-deficit AI recommendation.

![Well Node Status Dashboard Full View](docs/screenshots/well-node-status.png)

---

## Architecture & Simulation Flow

```mermaid
flowchart LR
    subgraph Inputs["Sidebar Environmental Controls & Settings"]
        S1["Soil Moisture (10-95%)"]
        S2["Well-Head Depth (80-250 m)"]
        S3["Solar Power (0-100%) & Temp"]
        S4["ET Rate (0.5x-1.8x) & Active Zone"]
        S5["AI Auto-Optimization & 6h Forecast"]
    end

    subgraph Core["Deterministic Metric & AI Decision Engine (app.py)"]
        AI["AI Pump Logic (ON < 35% & Solar > 20%)"]
        MET["Impact Calculator (Water, kWh, CO2 EF=0.516)"]
        SYNC["Synchronized 8-Node State Generator (W-01..W-08)"]
        HIST["Pre-Seeded Session History & 6h Forecast"]
    end

    subgraph Views["Interactive Streamlit Dashboard"]
        KPI["5 Impact KPI Cards & Hero Status"]
        MAP["Folium GIS Map (Esri Dark Gray + New Valley Polygon)"]
        TEL["Plotly Telemetry Charts & AI Recommendation"]
        ANA["Soil Moisture Gauge, Well Node Table & Solar/Grid Donut"]
    end

    Inputs --> AI
    Inputs --> MET
    AI --> MET
    AI --> SYNC
    MET --> HIST
    MET --> KPI
    SYNC --> MAP
    SYNC --> ANA
    HIST --> TEL
    AI --> TEL
    MET --> ANA
```

---

## Getting Started (Local Setup)

### Prerequisites
- Python **3.10+**

### Installation & Running Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/KareemMas3ud/smart-oasis-cop31.git
   cd smart-oasis-cop31
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows (PowerShell)
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

   # macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the dashboard:**
   ```bash
   streamlit run app.py
   ```
   *(If `streamlit` is not on your Windows PATH, run `python -m streamlit run app.py` instead.)*

5. Open `http://localhost:8501` in your browser.

---

## Project Structure

```text
smart-oasis-cop31/
├── app.py                                           # Streamlit app, deterministic AI engine, Folium map & Plotly charts
├── requirements.txt                                 # Python dependencies
├── .gitignore                                       # Ignores virtualenvs, caches, secrets, and OS artifacts
├── logo.png                                         # The British University in Egypt (BUE) logo
├── msedge_16FQ8Pxt3e-removebg-preview.png           # BUE COP31 Simulation emblem
├── docs/
│   ├── assets/
│   │   └── smart-oasis-cop31-showcase-16x9.png      # Standalone 1920x1080 (16:9) portfolio showcase cover
│   └── screenshots/
│       ├── dashboard-overview.png                   # Retina 1440x900 @2x Standby overview & KPIs
│       ├── gis-field-map-and-ai-engine.png          # Retina 1440x900 @2x New Valley GIS map & AI telemetry
│       ├── system-analytics.png                     # Retina 1440x900 @2x Gauges, table & solar/grid mix
│       ├── ai-active-pumping-preset.png             # Retina 1440x900 @2x Active AI pumping scenario
│       └── well-node-status.png                     # Retina 1440x900 @2x Full 8-column Well Node Status table
└── README.md                                        # Project documentation, gallery & architecture
```

---

## Author & Academic Credits

- **Author & Presenter:** **Kareem Mas3ud**
- **Academic Mentors:** **Dr. Sarah Hesham** & **Dr. Roqaya Negm**
- **Program:** **BUE COP31 Simulation (2026)** — Track One: SBSTA, The British University in Egypt
