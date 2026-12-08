# Plan de Projet — Répartition équilibrée (3 personnes)

**Projet :** Programming for Data Science — Final Project (ESILV A4 S7)  
**Dataset :** NASA Meteorite Landings (`archive/meteorite-landings.csv`)  
**Dépôt GitHub :** https://github.com/Viviengrl7503/meteorite-landings-data-science

---

## Vue d'ensemble de la répartition

Le projet (20 points + 1 point bonus) est découpé en **3 rôles équilibrés** en charge de travail, en complexité technique et en poids dans la notation.

| Rôle | Membre | Périmètre principal | Points couverts |
| :--- | :--- | :--- | :--- |
| **Membre 1 (Leader)** | *À compléter* | Données, Exploration, Requête 1 (Grouping), Intégration `__main__`, GitHub & DVLC | `2 + 1 + 1 = 4 pts` (+ intégration) |
| **Membre 2** | *À compléter* | Requête 2 (Frequent Pattern Mining / ML), Requête 3 (Temporel & Forecasting), Dataset externe (bonus) | `2 + 2 (+ 1 bonus) = 4 à 5 pts` |
| **Membre 3** | *À compléter* | Requête 4 (Spatial & Clustering), Dashboard interactif (Dash) + preuve HTML/PDF | `2 + 2 = 4 pts` |
| **Commun (Tous)** | *Les 3* | Slides, relecture croisée, maîtrise complète du notebook, soutenance 5 min + démo + Q&A | `8 pts` |

---

## Détail des responsabilités par personne

### Membre 1 — Chef d'équipe (Leader) : Données, Exploration & Requête 1
- **Validation & Organisation :**
  - Faire valider le dataset `meteorite-landings.csv` par l'enseignant.
  - Maintenir le dépôt GitHub (`README.md` informatif, structure propre, revue/merge des contributions).
  - Déposer les livrables finaux sur **DVLC** avant la dernière séance de TP (`familyNameLeader_notebook.ipynb`, `familyNameLeader_slides.pdf`, `familyNameLeader_dashboard.html/.pdf`).
- **Exploration & Nettoyage (`[2 pts]`) :**
  - Implémenter `load_data(file_path)` et `clean_data(df)` (gestion des valeurs manquantes, filtrage des années aberrantes ou coordonnées `(0, 0)`, justification de chaque suppression en commentaire/Markdown).
  - Implémenter `explore_data(df)` affichant : nombre de lignes/colonnes, types des colonnes, nombre de valeurs manquantes par colonne, plages de valeurs (min/max/statistiques).
  - Rédiger la cellule **Markdown** décrivant le dataset en langage humain + en-tête du notebook (noms des membres, rôle de leader, lien GitHub).
- **Requête 1 — Grouping (`[1 pt]`) :**
  - Implémenter une fonction de requête par regroupement (ex. nombre de météorites et masse moyenne/maximale par classe `recclass` ou comparaison `Fell` vs `Found`).
  - Produire la visualisation associée et la cellule **Markdown** détaillant le calcul, la signification et l'interprétation de l'indicateur.
- **Intégration finale :**
  - Assembler le bloc `if __name__ == "__main__":` appelant toutes les fonctions du projet et lançant le dashboard.
- **Slides :** Rédiger les slides *Introduction, Dataset, Exploration & Requête 1*.

---

### Membre 2 — Fouille de motifs (Requête 2), Analyse temporelle (Requête 3) & Bonus
- **Requête 2 — Frequent Pattern Mining / ML (`[2 pts]`) :**
  - Implémenter une fonction de fouille de motifs fréquents (ex. Apriori / FP-Growth sur des attributs discrétisés : catégorie de classe, tranche de masse, époque, hémisphère/région, statut `Fell`/`Found`) ou une technique vue en cours/d'autres cours (text mining sur les classes, classification, etc.).
  - Produire la visualisation des résultats (ex. graphe/bar chart des règles d'association par support/confiance/lift) et la cellule **Markdown** explicative complète.
- **Requête 3 — Dimension temporelle & Forecasting (`[2 pts]`) :**
  - Implémenter l'analyse temporelle de l'évolution des chutes/découvertes par année (`year`).
  - Appliquer une méthode de **prévision (forecasting)** vue en cours (ex. ARIMA, Exponential Smoothing, Prophet ou régression temporelle) avec évaluation du modèle.
  - Produire la visualisation (série historique + prévisions + intervalle de confiance) et la cellule **Markdown** explicative complète.
- **Bonus — Dataset externe (`[+1 pt]`, optionnel mais recommandé) :**
  - Intégrer un second dataset (ex. population mondiale ou densité démographique par pays/année) pour enrichir l'interprétation (ex. corrélation entre densité de population / expéditions et nombre de découvertes).
- **Slides :** Rédiger les slides *Requêtes 2 & 3 (et enrichissement externe)*.

---

### Membre 3 — Analyse spatiale (Requête 4) & Dashboard interactif
- **Requête 4 — Dimension spatiale & Clustering spatial (`[2 pts]`) :**
  - Implémenter le prétraitement géographique (`reclat`, `reclong`, nettoyage des coordonnées invalides).
  - Appliquer un algorithme de **clustering spatial** vu en cours (ex. DBSCAN avec métrique haversine ou K-Means géographique) pour identifier les grands foyers de chutes/découvertes (Antarctique, Sahara, Oman, États-Unis, etc.).
  - Produire une carte interactive (Plotly / Folium) présentant les clusters et rédiger la cellule **Markdown** explicative complète.
- **Dashboard de visualisation (`[2 pts]`) :**
  - Implémenter une fonction `create_dashboard(...)` / `run_dashboard(...)` avec **Python Dash** regroupant proprement les résultats des **4 requêtes** (les graphiques des Membres 1, 2 et 3).
  - Afficher clairement sur le dashboard : les **noms des 3 membres** et le **nom du dataset** (*NASA Meteorite Landings*).
  - Produire la **preuve de fonctionnement** : export `familyNameLeader_dashboard.html` ou `familyNameLeader_dashboard.pdf` (ou captures haute qualité intégrées dans un PDF).
- **Slides :** Rédiger les slides *Requête 4, Architecture du Dashboard & Conclusion*.

---

## Tâches communes et règles impératives (zéro pénalité)

Pour éviter les points négatifs décrits dans `Final_project.pdf`, **chaque membre** doit respecter ces règles sur sa partie :

- [ ] **Code en fonctions uniquement** (`def nom_fonction(...):`), appelé depuis `if __name__ == "__main__":` (`-2 pts` sinon).
- [ ] **En-tête obligatoire sur CHAQUE fonction** (`-2 pts` si une seule fonction n'est pas commentée) :
  ```python
  # Function to ...
  # Input: ...
  # Output: ...
  def my_function(df):
      ... # Comment on key lines
  ```
- [ ] **Justifier toutes les décisions** (colonnes supprimées, lignes filtrées, choix d'hyperparamètres) en commentaires ou Markdown.
- [ ] **Cellule Markdown obligatoire pour chaque indicateur** décrivant : *comment il est calculé*, *ce qu'il représente* et *comment l'interpréter* (`-2 pts` par indicateur manquant).
- [ ] **Maîtrise collective du notebook :** l'enseignant choisit **un membre au hasard juste avant la démo** pour présenter le notebook complet. Chaque membre doit donc lire et comprendre le code des deux autres.
- [ ] **Présence obligatoire des 3 membres** pendant toute la soutenance et le Q&A (`-8 pts` si un membre est absent ou incapable de répondre).

---

## Feuille de route conseillée

### Phase 1 — Initialisation & Validation (J1)
- [x] Créer le dépôt GitHub public et le `README.md`.
- [ ] Compléter les noms des 3 membres dans `README.md` et `plan.md`.
- [ ] Faire valider le dataset `meteorite-landings.csv` par l'enseignant.
- [ ] Mettre en place le squelette du notebook et les fonctions `load_data` / `clean_data` (Membre 1) pour que les Membres 2 et 3 travaillent sur le même DataFrame nettoyé.

### Phase 2 — Développement en parallèle
*(Conseil : développer chaque requête dans un module `.py` ou une branche Git dédiée `feat/exploration-q1`, `feat/q2-q3`, `feat/q4-dashboard` avant de fusionner dans le notebook final pour éviter les conflits de merge Jupyter.)*
- [ ] **Membre 1 :** Exploration (`explore_data`) + Requête 1 (Grouping).
- [ ] **Membre 2 :** Requête 2 (Frequent Pattern Mining / ML) + Requête 3 (Temporel & Forecasting) + Bonus externe.
- [ ] **Membre 3 :** Requête 4 (Spatial & Clustering) + maquette du Dashboard Dash.

### Phase 3 — Intégration & Dashboard
- [ ] Intégrer les 4 requêtes dans le dashboard Dash (Membre 3 avec appui de 1 & 2).
- [ ] Assembler le notebook final `familyNameLeader_notebook.ipynb` avec le bloc `if __name__ == "__main__":` (Membre 1).
- [ ] Exporter la preuve du dashboard (`familyNameLeader_dashboard.html` ou `.pdf`).
- [ ] Vérifier tous les commentaires de fonctions, cellules Markdown et exécution complète de bout en bout (*Restart & Run All*).

### Phase 4 — Slides, Relecture croisée & Soutenance
- [ ] Finaliser les slides (`familyNameLeader_slides.pdf`) pour une présentation de **5 minutes pile**.
- [ ] Faire une **relecture croisée** : chacun explique le code des autres pour être prêt à la démo tirée au sort.
- [ ] Pousser la version finale sur GitHub et déposer les livrables sur **DVLC avant la dernière séance de TP**.
