# Smart Oasis 🌿 — AI & IoT Groundwater Management Dashboard

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit%20Cloud-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://smart-oasis-cop31.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![BUE COP31](https://img.shields.io/badge/BUE%20COP31-Track%20One%3A%20SBSTA-10B981?style=for-the-badge)](https://smart-oasis-cop31.streamlit.app/)

> **🚀 Live App:** [**https://smart-oasis-cop31.streamlit.app/**](https://smart-oasis-cop31.streamlit.app/)

Developed for the **BUE COP31 Simulation (2026)** · **Track One: SBSTA** (Subsidiary Body for Scientific and Technological Advice) · **New Valley Governorate (Al-Wadi al-Jadid), Egypt**.

---

## 📌 Project Overview

**Smart Oasis** is an interactive, real-time AI and IoT simulation dashboard designed to optimize groundwater extraction across Egypt's New Valley Governorate. Traditional fixed-schedule agricultural irrigation relies heavily on grid electricity and over-extracts non-renewable aquifer reserves regardless of actual soil demand.

Smart Oasis models an integrated network of **8 solar-powered IoT well nodes** (`W-01` through `W-08` spanning Farafra, Dakhla, Kharga, Baris, Paris, and Bulaq) governed by a deterministic AI optimization engine. By continuously evaluating volumetric soil moisture, static well-head pumping depth, solar irradiance availability, ambient temperature, and seasonal evapotranspiration (ET) demand, the dashboard dynamically controls pumping cycles and quantifies real-time water conservation, grid energy savings, and CO₂ emissions offsets (calibrated to Egypt's grid emission factor of `0.516 kg CO₂/kWh`).

---

## ✨ Key Features

- **🎛️ Interactive IoT Control Panel (Sidebar):** Real-time simulation sliders for Volumetric Soil Moisture (`10–95%`), Well-Head Depth (`80–250 m`), Solar Power Available (`0–100%`), Ambient Temperature (`22–52 °C`), and Evapotranspiration Rate (`Very Low` to `Extreme`), alongside Active Zone filtering (`All Zones`, `Farafra`, `Dakhla`, `Kharga`, `Baris`), AI Auto-Optimization toggle, 6-hour Forecast toggle, and manual telemetry refresh.
- **📊 Real-Time Impact Metrics Bar:** Five custom glassmorphic KPI cards that deterministically recalculate against an ET-adjusted traditional irrigation baseline (`480 L/hr` and `3.5 kW` per well at `150 m` reference depth):
  - **Water Conserved (`%` & `m³/hr`)** vs. fixed-schedule traditional irrigation
  - **Daily Volume Saved (`m³/day`)** across all 8 wells with annual projection
  - **Grid Energy Reduced (`kWh`)** accounting for pumping depth and solar coverage
  - **CO₂ Offset (`kg CO₂e/hr` & annual `kgCO₂e/year`)** using Egypt's `0.516 kg/kWh` emission factor
  - **AI Efficiency Score (`%`)** composite system optimization index
- **🗺️ Interactive GIS Field Map (New Valley Governorate):** Dark-mode Esri World Dark Gray Folium map (keyless base + reference labels) rendering the GIS boundary polygon of New Valley Governorate (Al-Wadi al-Jadid) and all 8 synchronized well nodes with status-coded indicators (`Optimal`, `Low Moisture`, `Pump Active`), interactive popups/tooltips, and a floating legend.
- **📡 Live Telemetry & AI Recommendation Engine:**
  - Dynamic Pump Status banner (`PUMP ACTIVE` with pulsing alert vs. `STANDBY MODE`) triggering automatically when soil moisture drops below `35%` (with solar > `20%`) and holding offline above `70%`
  - **Soil Moisture Trend** Plotly area spline with optional 6-hour forecast and `Pump ON < 35%` / `Pump OFF > 70%` threshold bands
  - **Water Consumption & Solar Output** dual-axis Plotly bar + spline combo chart
  - Contextual **AI Recommendation Engine** delivering actionable operational guidance
- **📈 System Analytics Suite:**
  - **Volumetric Soil Moisture Gauge** with red (`< 35%`), amber (`35–70%`), and green (`> 70%`) operating bands
  - **Well Node Status Dashboard** synchronized live with the GIS map and filterable by oasis zone (`ID`, `Name`, `Zone`, `Moisture %`, `Flow L/hr`, `Depth m`, `Pump ON/OFF`, `Solar V`)
  - **Solar vs. Grid Energy Mix Donut Chart** visualizing live `kW` load split across all wells

---

## 🖼️ Screenshots / Dashboard Preview

### 1. Dashboard Overview & Real-Time Impact KPIs (16:9)
Default state (`Soil Moisture: 48%`, `Well Depth: 150 m`, `Solar Power: 75%`, `ET Rate: Moderate`) featuring the expanded IoT Control Panel, BUE & COP31 Simulation header, Hero Banner (`STANDBY MODE`), and all five Real-Time Impact Metric cards (`96.0%` water conserved, `88.5 m³/day` saved, `26.89 kWh` grid energy reduced, `14.31 kg/hr` CO₂ offset, `85%` AI efficiency score).

![Dashboard Overview and Real-Time Impact KPIs](screenshots/01_dashboard_overview.png)

### 2. Interactive New Valley GIS Map & Live Telemetry (16:9)
Keyless Esri World Dark Gray GIS field map of New Valley Governorate displaying the regional boundary polygon and 8 IoT well nodes (`W-01`–`W-08`), paired with the Live Telemetry & AI Engine showing `PUMP STATUS: STANDBY`, Soil Moisture Trend with 6-hour forecast and threshold bands, dual-axis Water Consumption & Solar Output chart, and AI Recommendation Engine.

![Interactive New Valley GIS Map and Live Telemetry](screenshots/02_gis_map_and_telemetry.png)

### 3. System Analytics — Moisture Gauge, Well Node Table & Energy Mix (16:9)
Full-width widescreen analytics view showcasing the AI Recommendation Engine (`Moisture within band 35–70%`), Volumetric Soil Moisture Gauge (`48%`, `+13%` above trigger threshold), complete 8-column synchronized Well Node Status Dashboard (`ID`, `Name`, `Zone`, `Moisture %`, `Flow L/hr`, `Depth m`, `Pump`, `Solar V`), and Solar vs. Grid Energy Mix donut chart (`75% Solar` / `25% Grid`).

![System Analytics Moisture Gauge Well Node Table and Energy Mix](screenshots/03_system_analytics.png)

### 4. AI Auto-Optimization Triggered — Active Pumping Scenario
When Soil Moisture drops to `23%` (below the `35%` AI trigger) under `High` evapotranspiration, the dashboard automatically switches to **`PUMP ACTIVE`** and recalculates all five impact KPIs (`65.7%` water conserved, `84.8 m³/day` saved, `25.76 kWh` grid energy reduced, `18.49 kg/hr` CO₂ offset) in real time.

![AI Auto-Optimization Active Pumping Overview](screenshots/04_ai_active_pumping_overview.png)

### 5. Active Pumping Field Map & Live Telemetry Response (16:9)
Widescreen field map updating active well nodes to red (`Pump Active`) across New Valley alongside the pulsing green **`PUMP STATUS: ACTIVE`** banner, elevated irrigation flow (`230 L/hr`), Soil Moisture Trend crossing beneath the `Pump ON < 35%` line, and critical-deficit AI recommendation.

![Active Pumping GIS Field Map and Telemetry](screenshots/05_active_telemetry_and_map.png)

### 6. Zone-Filtered Analytics & Sidebar System Settings
Sidebar scrolled to System Settings (`Active Zone: Farafra`, `AI Auto-Optimization`, `Show 6h Forecast`) and BUE COP31 Simulation credits, paired with the critical-deficit AI Recommendation Engine, red-zone Soil Moisture Gauge (`23%`), Farafra-filtered Well Node Status table (`W-01`, `W-07`), and live `10.1 kW Solar` Energy Mix donut.

![Zone-Filtered Analytics and Sidebar Settings](screenshots/06_zone_filtered_analytics.png)

---

## 🛠️ Tech Stack

| Category | Technologies |
| :--- | :--- |
| **Framework & UI** | [Streamlit](https://streamlit.io/), Custom Glassmorphic Dark CSS / HTML |
| **Geospatial Mapping** | [Folium](https://python-visualization.github.io/folium/), `streamlit-folium`, Esri World Dark Gray Base & Reference |
| **Data Visualization** | [Plotly](https://plotly.com/python/) (`plotly.graph_objects`) — Spline Area, Dual-Axis Combo, Gauge, Donut |
| **Data & Computation** | [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/) |
| **Deployment** | [Streamlit Community Cloud](https://smart-oasis-cop31.streamlit.app/) |

---

## 🚀 Local Setup

### Prerequisites
- Python **3.10+** installed on your system

### Installation & Running Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/KareemMas3ud/smart-oasis-cop31.git
   cd smart-oasis-cop31
   ```

2. **Install dependencies:**
   ```bash
   python -m pip install -r requirements.txt
   ```

3. **Run the Streamlit dashboard:**
   ```bash
   python -m streamlit run app.py
   ```
   *(Using `python -m streamlit run app.py` ensures reliable execution across Windows, macOS, and Linux without PATH issues.)*

4. Open the local URL shown in your terminal (typically `http://localhost:8501`).

---

## 📂 Project Structure

```text
smart-oasis-cop31/
├── app.py                                # Main Streamlit application, AI metric engine & visualizations
├── requirements.txt                      # Python package dependencies
├── logo.png                              # The British University in Egypt (BUE) logo
├── msedge_16FQ8Pxt3e-removebg-preview.png # BUE COP31 Simulation emblem
├── screenshots/                          # High-resolution dashboard preview screenshots
│   ├── 01_dashboard_overview.png
│   ├── 02_gis_map_and_telemetry.png
│   ├── 03_system_analytics.png
│   ├── 04_ai_active_pumping_overview.png
│   ├── 05_active_telemetry_and_map.png
│   └── 06_zone_filtered_analytics.png
└── README.md                             # Project documentation & live preview
```

---

## 👨‍💻 Author & Academic Credits

- **Author & Presenter:** **Kareem Mas3ud**
- **Academic Mentors:** **Dr. Sarah Hesham** & **Dr. Roqaya Negm**
- **Program:** **BUE COP31 Simulation (2026)** — Track One: SBSTA, The British University in Egypt
