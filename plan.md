# Plan de Projet — Répartition équilibrée (3 personnes)

**Projet :** Programming for Data Science — Final Project (ESILV A4 S7)  
**Dataset brut :** `archive/meteorite-landings.csv` (45 716 lignes, 10 colonnes)  
**Dataset nettoyé (prêt à l'emploi) :** `archive/meteorite-landings-clean.csv` (31 912 lignes, 9 colonnes, 0 valeur manquante) — généré par `data_cleaning.py`  
**Dépôt GitHub :** https://github.com/Viviengrl7503/meteorite-landings-data-science

---

## Travail déjà effectué (base commune)
- [x] Création du dépôt GitHub public, `.gitignore` et `README.md`.
- [x] **Nettoyage complet des données** dans `data_cleaning.py` (`load_data`, `clean_data`, `save_clean_data`) et génération de `archive/meteorite-landings-clean.csv` :
  - Suppression de la colonne redondante `GeoLocation` (déjà présente via `reclat` et `reclong`).
  - Suppression des lignes avec valeurs manquantes sur `mass`, `year`, `reclat`, `reclong`.
  - Filtrage des années futures aberrantes (`year > 2026`) et conversion de `year` en entier.
  - Filtrage des masses nulles ou négatives (`mass <= 0`).
  - Filtrage des coordonnées `(0, 0)` (valeurs manquantes encodées en zéro dans le dataset NASA) et hors bornes géographiques (`[-90, 90]` / `[-180, 180]`).
  - Suppression d'éventuels doublons sur `id`.

> **Conséquence :** les 3 membres peuvent travailler **immédiatement et 100 % en parallèle** sur la même base propre !

---

## Vue d'ensemble de la répartition

| Rôle | Membre | Périmètre principal | Points couverts |
| :--- | :--- | :--- | :--- |
| **Membre 1 (Leader)** | **Daiki4529** | Exploration, Requête 1 (Grouping), Dataset externe (bonus), Intégration `__main__`, GitHub & DVLC | `2 + 1 + 1 (+ 1 bonus) = 4 à 5 pts` |
| **Membre 2** | **Viviengrl7503** | Requête 2 (Frequent Pattern Mining / ML), Requête 3 (Temporel & Forecasting) | `2 + 2 = 4 pts` |
| **Membre 3** | **axel12334556** | Requête 4 (Spatial & Clustering), Dashboard interactif (Dash) + preuve HTML/PDF | `2 + 2 = 4 pts` |
| **Commun (Tous)** | *Les 3* | Slides, relecture croisée, maîtrise complète du notebook, soutenance 5 min + démo + Q&A | `8 pts` |

---

## Convention technique (pour travailler sans se bloquer)
- Chaque fonction de requête prend `df_clean` en entrée et **retourne une figure Plotly (`fig`)** (et éventuellement un DataFrame résultat).
- Ainsi, le **Membre 3** peut construire tout le Dashboard Dash dès le jour 1 avec des graphiques placeholders, puis brancher `fig1`, `fig2`, `fig3`, `fig4` en quelques minutes à la fin.

---

## Détail des responsabilités par personne

### Membre 1 — Daiki4529 (Chef d'équipe / Leader) : Exploration, Requête 1, Bonus & Intégration
- **Validation & Organisation :**
  - Faire valider le dataset `meteorite-landings.csv` par l'enseignant.
  - Maintenir le dépôt GitHub (`README.md` informatif, revue/merge des branches).
  - Déposer les livrables finaux sur **DVLC** avant la dernière séance de TP (`familyNameLeader_notebook.ipynb`, `familyNameLeader_slides.pdf`, `familyNameLeader_dashboard.html/.pdf`).
- **Exploration des données (`[2 pts]`) :**
  - Implémenter `explore_data(df_raw, df_clean)` affichant sur les données : nombre de lignes/colonnes, types des colonnes, nombre de valeurs manquantes par colonne (avant/après nettoyage), plages de valeurs (min/max/statistiques).
  - Rédiger la cellule **Markdown** décrivant le dataset en langage humain, la justification des choix de nettoyage (`data_cleaning.py`), et l'en-tête du notebook (noms des membres, rôle de leader, lien GitHub).
- **Requête 1 — Grouping (`[1 pt]`) :**
  - Implémenter une fonction de requête par regroupement (ex. nombre de météorites et masse moyenne/maximale par classe `recclass` ou comparaison `Fell` vs `Found`).
  - Retourner une figure Plotly (`fig1`) et rédiger la cellule **Markdown** détaillant le calcul, la signification et l'interprétation de l'indicateur.
- **Bonus — Dataset externe (`[+1 pt]`, optionnel mais recommandé) :**
  - Intégrer un second dataset (ex. population mondiale ou superficie/densité par pays) pour enrichir l'interprétation des résultats (ex. biais de découverte liés à la densité de population).
- **Intégration finale :**
  - Assembler le bloc `if __name__ == "__main__":` appelant `load_data`, `clean_data`, `explore_data`, les 4 requêtes et le lancement du dashboard.
- **Slides :** Rédiger les slides *Introduction, Dataset, Exploration, Requête 1 & Bonus*.

---

### Membre 2 — Viviengrl7503 : Fouille de motifs (Requête 2) & Analyse temporelle (Requête 3)
- **Requête 2 — Frequent Pattern Mining / ML (`[2 pts]`) :**
  - Implémenter une fonction de fouille de motifs fréquents (ex. Apriori / FP-Growth sur des attributs discrétisés : catégorie de classe, tranche de masse, époque, hémisphère, statut `Fell`/`Found`) ou une technique vue dans d'autres cours (text mining sur les classes, classification, etc.).
  - Retourner une figure Plotly (`fig2`) des résultats (ex. règles d'association par support/confiance/lift) et rédiger la cellule **Markdown** explicative complète.
- **Requête 3 — Dimension temporelle & Forecasting (`[2 pts]`) :**
  - Implémenter l'analyse temporelle de l'évolution des chutes/découvertes par année (`year`).
  - Appliquer une méthode de **prévision (forecasting)** vue en cours (ex. ARIMA, Exponential Smoothing, Prophet ou régression temporelle) avec évaluation du modèle.
  - Retourner une figure Plotly (`fig3`) (série historique + prévisions) et rédiger la cellule **Markdown** explicative complète.
- **Slides :** Rédiger les slides *Requêtes 2 & 3*.

---

### Membre 3 — axel12334556 : Analyse spatiale (Requête 4) & Dashboard interactif
- **Requête 4 — Dimension spatiale & Clustering spatial (`[2 pts]`) :**
  - Appliquer un algorithme de **clustering spatial** vu en cours sur `(reclat, reclong)` (ex. DBSCAN avec métrique haversine ou K-Means géographique) pour identifier les grands foyers de chutes/découvertes (Antarctique, Sahara, Oman, États-Unis, etc.).
  - Retourner une carte interactive Plotly (`fig4`) présentant les clusters et rédiger la cellule **Markdown** explicative complète.
- **Dashboard de visualisation (`[2 pts]`) :**
  - Implémenter `create_dashboard(fig1, fig2, fig3, fig4)` / `run_dashboard(...)` avec **Python Dash** regroupant les **4 requêtes**.
  - Afficher clairement sur le dashboard : les **noms des 3 membres** et le **nom du dataset** (*NASA Meteorite Landings*).
  - Produire la **preuve de fonctionnement** : export `familyNameLeader_dashboard.html` ou `familyNameLeader_dashboard.pdf`.
- **Slides :** Rédiger les slides *Requête 4, Architecture du Dashboard & Conclusion*.

---

## Règles impératives (zéro pénalité)

- [ ] **Code organisé en fonctions** (`def nom_fonction(...):`), appelé depuis `if __name__ == "__main__":` (`-2 pts` sinon).
- [ ] **En-tête obligatoire sur CHAQUE fonction** (`-2 pts` si une seule fonction n'est pas commentée) :
  ```python
  # Function to ...
  # Input: ...
  # Output: ...
  def my_function(df):
      ... # Comment on key lines
  ```
- [ ] **Justifier toutes les décisions** (colonnes supprimées, filtrages, hyperparamètres) en commentaires ou Markdown.
- [ ] **Cellule Markdown obligatoire pour chaque indicateur** : calcul, signification, interprétation (`-2 pts` par indicateur manquant).
- [ ] **Maîtrise collective du notebook :** l'enseignant tire au sort **1 membre juste avant la démo** pour présenter tout le notebook.
- [ ] **Présence obligatoire des 3 membres** pendant toute la présentation et le Q&A (`-8 pts` en cas d'absence).

---

## Feuille de route

### Phase 1 — Initialisation (quasi terminée)
- [x] Créer le dépôt GitHub public et le `README.md`.
- [x] Nettoyer les données (`data_cleaning.py` → `archive/meteorite-landings-clean.csv`).
- [x] Compléter les noms des 3 membres dans `README.md` et `plan.md`.
- [ ] Faire valider le dataset par l'enseignant.

### Phase 2 — Développement 100 % en parallèle
*(Conseil : utiliser des branches Git dédiées `feat/exploration-q1`, `feat/q2-q3`, `feat/q4-dashboard`.)*
- [x] **Membre 1 :** `explore_data` + Requête 1 (`fig1`) + Bonus dataset externe → `BARTH_notebook.ipynb` (branche `feat/exploration-q1`, dataset externe Natural Earth dans `archive/external/`).
- [ ] **Membre 2 :** Requête 2 (`fig2`) + Requête 3 (`fig3`).
- [x] **Membre 3 :** Requête 4 (`fig4`) + Dashboard Dash (avec placeholders au départ) → `spatial_dashboard.py`, textes dans `docs/membre3_q4_dashboard.md`.

### Phase 3 — Intégration & Vérification
- [ ] Brancher `fig1`, `fig2`, `fig3`, `fig4` dans le dashboard Dash (Membre 3) et exporter la preuve HTML/PDF.
- [ ] Assembler le notebook final `familyNameLeader_notebook.ipynb` avec `if __name__ == "__main__":` (Membre 1).
  - [x] Bloc `__main__` créé dans `BARTH_notebook.ipynb` (load → clean → explore → Requête 1 → bonus) ; Requêtes 2, 3, 4 et dashboard en appels `TODO` commentés, à brancher après merge des branches `feat/q2-q3` et `feat/q4-dashboard`.
- [ ] Vérifier *Restart & Run All*, tous les commentaires de fonctions et toutes les cellules Markdown.

### Phase 4 — Slides, Relecture croisée & Soutenance
- [ ] Finaliser `familyNameLeader_slides.pdf` (5 minutes pile).
- [ ] Relecture croisée du notebook complet par les 3 membres.
- [ ] Pousser sur GitHub et déposer les livrables sur **DVLC avant la dernière séance de TP**.
