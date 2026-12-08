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
- **Daiki4529** *(Team Leader — Membre 1)*
- **Viviengrl7503** *(Member — Membre 2)*
- **axel12334556** *(Member — Membre 3)*

## Repository Structure

```text
.
├── archive/
│   ├── meteorite-landings.csv        # Raw multidimensional dataset (45,716 rows)
│   └── meteorite-landings-clean.csv  # Cleaned dataset (31,912 rows, 0 missing values)
├── data_cleaning.py                  # Data loading & cleaning functions
├── spatial_dashboard.py              # Query 4 (DBSCAN spatial clustering) + Dash dashboard & HTML export
├── docs/
│   └── membre3_q4_dashboard.md       # Markdown cells & slide notes for Query 4 and the dashboard
├── plan.md                           # Balanced 3-person project plan & roadmap
├── Final_project.pdf                 # Project instructions & grading rubric
├── README.md                         # Project documentation
└── .gitignore
```

*(The Jupyter notebook, dashboard export, and presentation slides will be added as the project progresses.)*

## Planned Analysis & Deliverables
1. **Data Exploration:** Summary statistics, data types, missing values, value ranges, and dataset description.
2. **Information Building (4 Queries):**
   - Grouping query (aggregations)
   - Frequent pattern mining / advanced ML technique
   - Temporal analysis & forecasting
   - Spatial analysis & spatial clustering
3. **Interactive Visualization Dashboard:** Built with Python Dash displaying all four indicators, dataset name, and team members.
4. **Presentation & Live Demo:** 5-minute presentation slides (PDF) + live notebook demo.
