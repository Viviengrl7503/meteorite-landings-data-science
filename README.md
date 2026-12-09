# Meteorite Landings — Programming for Data Science (Final Project)

**Course:** Programming for Data Science (ESILV — A4 S7)  
**Instructor:** Hugo ALATRISTA-SALAS

## Project Overview

This project applies the **Knowledge Discovery in Databases (KDD)** process to analyze a multidimensional dataset and build an interactive visualization dashboard.

### Dataset
- **Source file:** `archive/meteorite-landings.csv` (NASA Meteorite Landings)
- **Dimensions:**
  - **Temporal:** Year of fall/discovery (`year`)
  - **Spatial:** Geographic coordinates (`reclat`, `reclong`, `GeoLocation`)
  - **Analytical:** Meteorite classification, mass, fall status (`recclass`, `mass`, `fall`, `nametype`)

## Team Members
- **Jonas Barth** (`Daiki4529`) *(Team Leader — Member 1)*
- **Vivien Gruel** (`Viviengrl7503`) *(Member 2)*
- **Axel Bonneau** (`axel12334556`) *(Member 3)*

## Repository Structure

```text
.
├── archive/
│   ├── meteorite-landings.csv        # Raw multidimensional dataset (45,716 rows)
│   ├── meteorite-landings-clean.csv  # Cleaned dataset (31,912 rows, 0 missing values)
│   └── external/
│       └── ne_50m_admin_0_countries.zip  # External dataset: Natural Earth countries + population (bonus)
├── BARTH_notebook.ipynb              # Final integrated notebook: Exploration, Queries 1–4, Bonus, Dash Dashboard & __main__
├── BARTH_dashboard.html              # Standalone interactive HTML proof of the dashboard (4 queries)
├── data_cleaning.py                  # Data loading & cleaning functions (imported by the notebook)
├── member2_q2_q3.py                  # Query 2 (FP-Growth) & Query 3 (Temporal Forecasting)
├── member2_q2_q3.ipynb               # Member 2 standalone notebook
├── spatial_dashboard.py              # Query 4 (DBSCAN spatial clustering) + Dash dashboard & HTML export
├── docs/
│   └── membre3_q4_dashboard.md       # Markdown cells & slide notes for Query 4 and the dashboard
├── requirements.txt                  # Python dependencies
├── plan.md                           # Balanced 3-person project plan & roadmap
├── Final_project.pdf                 # Project instructions & grading rubric
├── README.md                         # Project documentation
└── .gitignore
```

*(All four queries, the external dataset bonus, the integrated notebook `BARTH_notebook.ipynb`, and the standalone interactive dashboard proof `BARTH_dashboard.html` are complete and verified.)*

## How to Run

```bash
# 1. Create a virtual environment and install the dependencies
python -m venv .venv
.venv\Scripts\activate            # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt

# 2. (Optional) regenerate the cleaned CSV from the raw data
python data_cleaning.py

# 3. Open the notebook and run all cells (Restart & Run All)...
jupyter lab BARTH_notebook.ipynb

# ...or execute it end to end from the command line
jupyter nbconvert --execute --to notebook --inplace BARTH_notebook.ipynb
```

Run the commands from the repository root: the notebook imports `load_data` / `clean_data` from `data_cleaning.py`
and reads the data with relative paths (`archive/...`).

## External Dataset (bonus)

- **Natural Earth — Admin 0 – Countries, 1:50m, v5.1.1** (public domain): country polygons with population estimates (`POP_EST`, 2019).  
  Source: https://www.naturalearthdata.com/downloads/50m-cultural-vectors/50m-admin-0-countries-2/  
  File: https://naciscdn.org/naturalearth/50m/cultural/ne_50m_admin_0_countries.zip
- The file is versioned in `archive/external/` so the notebook runs offline; if it is missing, the notebook downloads it.
- Used to assign each meteorite to a country (spatial join) and to relate discoveries to population density
  (discovery bias: finds in Antarctica and deserts vs witnessed falls in populated countries).

## Planned Analysis & Deliverables
1. **Data Exploration:** Summary statistics, data types, missing values, value ranges, and dataset description.
2. **Information Building (4 Queries):**
   - Grouping query (aggregations)
   - Frequent pattern mining / advanced ML technique
   - Temporal analysis & forecasting
   - Spatial analysis & spatial clustering
3. **Interactive Visualization Dashboard:** Built with Python Dash displaying all four indicators, dataset name, and team members.
4. **Presentation & Live Demo:** 5-minute presentation slides (PDF) + live notebook demo.
