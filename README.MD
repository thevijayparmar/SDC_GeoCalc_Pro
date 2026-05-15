# 🌍 GeoCalc Pro V13
**The Ultimate ODOT/AASHTO LRFD Shoring Suite**

Welcome to **GeoCalc Pro V13**, a state-of-the-art, interactive calculation engine for designing and analyzing shoring systems and retaining walls. Built with Python and Streamlit, this tool seamlessly blends heavy-duty geotechnical engineering formulas with a sleek, user-friendly interface. 

Say goodbye to clunky, outdated spreadsheets. Whether you're balancing active earth pressures or trying to nail down that perfect embedment depth, GeoCalc Pro does the heavy lifting so you can focus on the design. 🏗️

---

## 🎯 Where Can It Be Used?

GeoCalc Pro is designed for structural and geotechnical engineers dealing with earth-retaining structures, specifically tuned for compliance with **Ohio DOT (ODOT)** and **AASHTO** standards.

* **Highway & Infrastructure Projects:** Fully compliant with the ODOT Geotechnical Design Manual (July 2025) and Bridge Design Manual (Section 307).
* **Deep Excavations:** Design temporary shoring systems including cantilever, anchored, or braced walls.
* **Permanent Retaining Walls:** Calculate precise embedment and structural requirements, complete with 75-year design life corrosion checks.
* **Value Engineering & Rapid Prototyping:** Instantly test "what-if" scenarios by modifying soil layers, surcharges, and pile types in real-time.
* **Site-Specific Constraints:** Effortlessly manage complex groundwater tables, heavy traffic surcharges, or adjacent foundations.

---

## 🛠️ Key Features & Functions

GeoCalc Pro isn't just a calculator; it's a full-stack design assistant. Here is what is under the hood:

### 1. Robust Wall Types
* Supports **Sheet Piles, Drilled Soldier Piles, Driven Soldier Piles, Secant/Tangent Walls**, and **Concrete/Slurry Walls**.
* Auto-selects optimal steel sections (HP, W, or PZ shapes) based on calculated max moments and AISC ASD allowable bending ratios.

### 2. Advanced Earth Pressure Engine
* **Active Pressures ($K_a$):** Coulomb theory applied rigorously.
* **Passive Pressures ($K_p$):** Caquot-Kerisel empirical fits (incorporating $\delta/\phi$ scaling).
* **LRFD Ready:** Native integration of AASHTO Table 3.4.1-1 Load Factors ($\gamma_{EH}$, $\gamma_{ES}$, $\gamma_{LS}$, $\gamma_{WA}$) and Resistance Factors ($\phi_{ep}$).

### 3. Dynamic Soil Stratigraphy
* Build multi-layered soil profiles with ease.
* Auto-conversion for equivalent clays (Cohesion $\rightarrow$ $N_{spt}$ $\rightarrow$ $\phi$).
* Accounts for distinct active and passive groundwater tables.

### 4. Versatile Surcharge Loading
* Apply **Uniform, Strip, Line,** or **Point** surcharges.
* Calculates lateral distributions utilizing AASHTO elastic half-space equations.

### 5. Automated Compliance & Checks
* **ODOT Deflection Limits:** Checks if your wall respects the strict 2.0" pavement proximity limit or the standard $0.01 \times H$ limit.
* **Passive Neglect & Scour:** Automatically zeroes out passive resistance in frost/disturbance zones or scour depths.
* **Vertical Bearing Capacity:** Alpha/Beta methods for evaluating axial load resistance.

### 6. Interactive Visualizations
No more guessing what the numbers mean. GeoCalc Pro generates beautiful, interactive Plotly charts instantly:
* Earth Pressure Diagrams (Active, Passive, Water, Surcharge distributions)
* Shear, Moment, and Deflection envelopes.

### 7. Save, Load & Share
* Export your configurations to `.json` or load up previous profiles to pick up exactly where you left off. 

---

## 🚀 Getting Started

To fire up GeoCalc Pro on your local machine:

1. **Clone the repository** (or download the source file).
2. **Install the required dependencies:**
   ```bash
   pip install streamlit numpy pandas plotly