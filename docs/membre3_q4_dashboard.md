# Membre 3 — axel12334556 : Requête 4 (spatial) & Dashboard

Code : `spatial_dashboard.py` (à la racine du dépôt).
Ce fichier contient les cellules **Markdown** à copier dans le notebook final, puis les notes pour les slides.

---

## Cellules à intégrer dans le notebook (Membre 1 assemble)

### Cellule code — import
```python
from spatial_dashboard import (compute_k_distance, query4_spatial, make_placeholder_figure,
                               create_dashboard, run_dashboard, export_dashboard_html)
```

### Cellule Markdown — Query 4 : Spatial clustering of meteorite landings

**What the indicator represents.** Query 4 looks for the geographical areas where meteorites are
concentrated. Each dense area is a *cluster*; meteorites that do not belong to any dense area are
labelled *noise* (isolated finds or falls).

**How it is calculated.**
1. We use the coordinates `reclat` and `reclong` of the 31,689 meteorites of the cleaned dataset
   (31,912 rows minus 223 *Yamato* meteorites whose latitude is recorded as 0.0 although they were
   found in Antarctica — a data-entry error that would otherwise create a fake cluster in Kenya).
2. Coordinates are converted to radians and compared with the **haversine** (great-circle) distance,
   because Euclidean distance on latitude/longitude is wrong on a sphere, especially near the poles,
   where most meteorites are.
3. We apply **DBSCAN** (density-based clustering seen in class). It does not need the number of clusters
   in advance, finds clusters of any shape, and separates isolated points as noise.
4. Hyperparameters:
   - `min_samples = 50`: a zone needs at least 50 meteorites to count as a collection area.
   - `eps = 100 km`: chosen with the **k-distance graph** (`compute_k_distance`, k = 50): the curve
     bends upwards around 100 km. We also tested 150, 200 and 300 km: larger values merge distinct
     Antarctic ice fields, which hides information.
5. For each cluster we compute: number of meteorites, centroid (mean lat/lon), total mass (kg), share
   of observed falls (`Fell`), and a region name from the centroid.

**Result.** DBSCAN finds **22 clusters** containing **90 %** of the meteorites; 3,202 meteorites (10 %)
are noise.
- **Antarctica**: 11 clusters, **22,013 meteorites (69 %)**. The three biggest clusters are all there
  (5,776, 4,887 and 4,083 meteorites).
- **Hot deserts**: Oman / Dhofar (2,976), several Sahara clusters (Libya, Algeria, Morocco), Atacama
  in Chile (384), the Nullarbor plain in Australia (392).
- **United States**: 3 clusters (Texas/New Mexico, Mojave desert).

**Interpretation.** The clusters do **not** show where meteorites fall more often: meteorites fall
roughly uniformly over the Earth. They show where meteorites are **easiest to find and keep**: ice
fields and dry deserts, where a dark stone stands out on a light surface and erodes slowly, and where
organised search expeditions take place. The proof is the `Fell` column: **99.6 % of the 1,064 observed
falls are noise**. Observed falls are scattered near populated areas (someone saw them), whereas every
cluster is made almost only of `Found` meteorites. The spatial distribution of the dataset is therefore
driven by a **collection bias**, which must be kept in mind when interpreting the other queries.

**How to read the map.** One colour per cluster (legend: region, cluster id, size), grey points = noise.
Hover over a point to see its name, class, mass, year and fall status.

### Cellule Markdown — Interactive dashboard

The dashboard is built with **Python Dash** (`create_dashboard`). It shows the dataset name
(*NASA Meteorite Landings*), the three team members and one tab per query (Q1 grouping, Q2 frequent
patterns / ML, Q3 temporal & forecasting, Q4 spatial clustering). Every figure stays interactive
(zoom, hover, legend filtering). `run_dashboard` launches it on http://127.0.0.1:8050 (or inside the
notebook with `jupyter_mode="inline"`). As proof that it works, `export_dashboard_html` writes a
self-contained HTML file with the same header and the four figures: `familyNameLeader_dashboard.html`.

### Lignes pour le bloc `if __name__ == "__main__":`
```python
    # Step 2.4: Query 4 — spatial clustering (DBSCAN, haversine)
    fig_kdist = compute_k_distance(df_clean, k=50)   # justification of eps
    fig4, summary4 = query4_spatial(df_clean, eps_km=100, min_samples=50)

    # Step 3: Dashboard + HTML proof
    export_dashboard_html([fig1, fig2, fig3, fig4], "familyNameLeader_dashboard.html")
    app = create_dashboard(fig1, fig2, fig3, fig4)
    run_dashboard(app, jupyter_mode="inline")
```

---

## Notes pour les slides (Requête 4, Dashboard, Conclusion)

**Slide — Requête 4 : clustering spatial**
- DBSCAN + distance haversine sur (lat, lon) ; eps = 100 km (courbe k-distance), min_samples = 50.
- 22 foyers, 90 % des météorites ; 69 % en Antarctique.
- Visuel : la carte `fig4`.

**Slide — Ce que montrent les clusters**
- Les clusters = zones de collecte (glace, déserts), pas zones où il tombe plus de météorites.
- 99,6 % des chutes observées (`Fell`) sont hors cluster → biais de collecte.

**Slide — Architecture du dashboard**
- `df_clean` → 4 fonctions de requête → `fig1..fig4` → `create_dashboard` (Dash, 4 onglets) + export HTML.
- En-tête : nom du dataset + 3 membres.

**Slide — Conclusion**
- Résumer en une phrase chaque requête (à compléter avec Daiki et Vivien).
- Limite principale : biais de découverte (lien avec le dataset externe du bonus de Daiki).

---

## Points à signaler à l'équipe
- **Yamato à latitude 0** : 223 lignes avec une latitude fausse. Je les retire dans la requête 4 ;
  Vivien/Daiki peuvent choisir de les retirer directement dans `clean_data` pour toutes les requêtes.
- **Dépendances** : `pip install pandas numpy scikit-learn plotly dash`.
- `familyNameLeader` est à remplacer par le nom de famille de Daiki pour l'export final.
