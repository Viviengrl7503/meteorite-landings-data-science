# Spatial analysis (Query 4) and interactive dashboard module for the Meteorite Landings dataset
# Author: axel12334556 (Membre 3)
# Follows the coding conventions required by Final_project.pdf and the convention of plan.md:
# every query function takes df_clean as input and returns a Plotly figure (+ optional DataFrame).

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
from sklearn.cluster import DBSCAN
from sklearn.neighbors import NearestNeighbors

from data_cleaning import load_data

# Mean Earth radius in km, used to convert kilometres into radians for the haversine metric
EARTH_RADIUS_KM = 6371.0088

# Default team information displayed on the dashboard
TEAM_MEMBERS = [
    "Jonas Barth (Team Leader)",
    "Vivien Gruel",
    "Axel Bonneau",
]
DATASET_NAME = "NASA Meteorite Landings"


# Function to compute the sorted distance of each meteorite to its k-th nearest neighbour (k-distance graph)
# Input: df (pd.DataFrame) - cleaned dataframe with 'reclat' and 'reclong'; k (int) - neighbour rank (= DBSCAN min_samples)
# Output: fig (plotly Figure) - k-distance curve in km, used to justify the DBSCAN 'eps' hyperparameter
def compute_k_distance(df, k=50):
    # Convert coordinates from degrees to radians, as required by the haversine metric
    coords = np.radians(df[["reclat", "reclong"]].to_numpy())
    # Fit a nearest-neighbour model with the great-circle (haversine) distance
    nn = NearestNeighbors(n_neighbors=k, metric="haversine", algorithm="ball_tree").fit(coords)
    distances, _ = nn.kneighbors(coords)
    # Keep the distance to the k-th neighbour, convert radians -> km, and sort increasingly
    k_dist_km = np.sort(distances[:, -1] * EARTH_RADIUS_KM)
    # Plot the curve on a log scale: the "elbow" indicates a sensible eps value
    fig = px.line(
        x=np.arange(len(k_dist_km)),
        y=k_dist_km,
        log_y=True,
        labels={"x": "Meteorites (sorted)", "y": f"Distance to {k}-th neighbour (km)"},
        title=f"k-distance graph (k = {k}) — choice of DBSCAN eps",
    )
    # Draw a reference line at the chosen eps value (100 km)
    fig.add_hline(y=100, line_dash="dash", line_color="red", annotation_text="eps = 100 km")
    return fig


# Function to give a human-readable region name to a cluster from its centroid coordinates
# Input: lat (float) - centroid latitude; lon (float) - centroid longitude
# Output: region (str) - approximate geographical region name
def label_region(lat, lon):
    # Rough bounding boxes of the main meteorite collection areas (ordered from most to least specific)
    if lat < -60:
        return "Antarctica"
    if 15 <= lat <= 27 and 50 <= lon <= 60:
        return "Oman (Dhofar desert)"
    if 15 <= lat <= 35 and -20 <= lon <= 35:
        return "Sahara (North Africa)"
    if -35 <= lat <= -15 and -75 <= lon <= -65:
        return "Atacama (Chile)"
    if -45 <= lat <= -10 and 110 <= lon <= 155:
        return "Australia (Nullarbor)"
    if 25 <= lat <= 50 and -125 <= lon <= -65:
        return "United States"
    if 35 <= lat <= 70 and -10 <= lon <= 60:
        return "Europe"
    if 20 <= lat <= 50 and 60 <= lon <= 150:
        return "Asia"
    return f"Other ({lat:.1f}, {lon:.1f})"


# Function to apply DBSCAN spatial clustering (haversine distance) on meteorite coordinates
# Input: df (pd.DataFrame) - cleaned dataframe; eps_km (float) - neighbourhood radius in km;
#        min_samples (int) - minimum number of meteorites to form a dense area
# Output: df_clusters (pd.DataFrame) - input dataframe + 'cluster' column (-1 = noise / isolated meteorite);
#         summary (pd.DataFrame) - one row per cluster (size, centroid, region, total mass, share of 'Fell')
def spatial_clustering(df, eps_km=100, min_samples=50):
    # Remove the 223 'Yamato' meteorites recorded at latitude 0.0: they were found in the Yamato
    # Mountains (Antarctica, ~71.5°S), so their latitude is a data-entry error; keeping them would
    # create a fake cluster in Kenya. (data_cleaning.py only removes the (0, 0) placeholder pairs.)
    bad_lat = df["name"].str.startswith("Yamato") & (df["reclat"] == 0)
    df_clusters = df[~bad_lat].copy()
    # Haversine works on (lat, lon) in radians and returns angular distances
    coords = np.radians(df_clusters[["reclat", "reclong"]].to_numpy())
    # eps is given in km for readability, then converted to radians (distance / Earth radius)
    model = DBSCAN(
        eps=eps_km / EARTH_RADIUS_KM,
        min_samples=min_samples,
        metric="haversine",
        algorithm="ball_tree",  # ball_tree supports the haversine metric efficiently
    )
    df_clusters["cluster"] = model.fit_predict(coords)

    # Build a summary table for real clusters only (label -1 is DBSCAN noise)
    clustered = df_clusters[df_clusters["cluster"] >= 0]
    summary = (
        clustered.groupby("cluster")
        .agg(
            n_meteorites=("id", "count"),
            centroid_lat=("reclat", "mean"),
            centroid_lon=("reclong", "mean"),
            total_mass_kg=("mass", lambda m: m.sum() / 1000),  # mass is in grams in the dataset
            share_fell=("fall", lambda f: (f == "Fell").mean()),  # observed falls vs later finds
        )
        .reset_index()
        .sort_values("n_meteorites", ascending=False)
        .reset_index(drop=True)
    )
    # Attach a readable region name to each cluster centroid
    summary["region"] = [
        label_region(lat, lon) for lat, lon in zip(summary["centroid_lat"], summary["centroid_lon"])
    ]
    return df_clusters, summary


# Function to draw the interactive world map of the spatial clusters (Query 4 indicator)
# Input: df_clusters (pd.DataFrame) - output of spatial_clustering; summary (pd.DataFrame) - cluster summary
# Output: fig4 (plotly Figure) - world map, one colour per cluster, noise points in grey
def plot_spatial_clusters(df_clusters, summary):
    df_plot = df_clusters.copy()
    # Map each cluster id to "Region (#id, n=...)" so the legend is understandable by a human
    names = {
        row.cluster: f"{row.region} — #{row.cluster} (n={row.n_meteorites})"
        for row in summary.itertuples()
    }
    df_plot["cluster_name"] = df_plot["cluster"].map(names).fillna("Noise (isolated)")
    # Order the legend: biggest clusters first, noise last
    order = [names[c] for c in summary["cluster"]] + ["Noise (isolated)"]
    fig4 = px.scatter_geo(
        df_plot,
        lat="reclat",
        lon="reclong",
        color="cluster_name",
        category_orders={"cluster_name": order},
        hover_name="name",
        hover_data={"recclass": True, "mass": True, "year": True, "fall": True,
                    "reclat": False, "reclong": False, "cluster_name": False},
        projection="natural earth",
        title="Query 4 — Spatial clusters of meteorite landings (DBSCAN, haversine, eps = 100 km)",
        color_discrete_sequence=px.colors.qualitative.Dark24,
    )
    # Make noise points grey and small so that clusters stand out
    fig4.for_each_trace(
        lambda t: t.update(marker=dict(color="lightgrey", size=3)) if t.name == "Noise (isolated)"
        else t.update(marker=dict(size=4))
    )
    fig4.update_layout(legend_title_text="Cluster", height=600, margin=dict(l=0, r=0, t=50, b=0))
    return fig4


# Function to run the full Query 4 pipeline (clustering + map) with the signature agreed in plan.md
# Input: df (pd.DataFrame) - cleaned dataframe; eps_km (float); min_samples (int)
# Output: fig4 (plotly Figure) - cluster map; summary (pd.DataFrame) - cluster summary table
def query4_spatial(df, eps_km=100, min_samples=50):
    df_clusters, summary = spatial_clustering(df, eps_km=eps_km, min_samples=min_samples)
    fig4 = plot_spatial_clusters(df_clusters, summary)
    return fig4, summary


# Function to create an empty placeholder figure while a teammate's query is not ready yet
# Input: title (str) - text displayed in the placeholder
# Output: fig (plotly Figure) - empty figure with a centred message
def make_placeholder_figure(title):
    fig = go.Figure()
    # Centred annotation explaining which query will be plugged here
    fig.add_annotation(text=f"{title}<br>(coming soon)", showarrow=False, font=dict(size=18),
                       x=0.5, y=0.5, xref="paper", yref="paper")
    fig.update_layout(xaxis_visible=False, yaxis_visible=False, height=400)
    return fig


# Function to build the Dash application gathering the 4 query indicators
# Input: fig1, fig2, fig3, fig4 (plotly Figures) - one figure per query;
#        members (list of str) - team members; dataset_name (str) - name of the dataset
# Output: app (dash.Dash) - configured Dash application (not yet running)
def create_dashboard(fig1, fig2, fig3, fig4, members=TEAM_MEMBERS, dataset_name=DATASET_NAME):
    # Import Dash here so the analysis part of the module works even without Dash installed
    from dash import Dash, dcc, html

    app = Dash(__name__)
    app.title = f"{dataset_name} — Dashboard"
    # One tab per query keeps the page readable and lets the presenter switch quickly during the demo
    tabs = [
        ("Q1 — Grouping", fig1),
        ("Q2 — Frequent patterns / ML", fig2),
        ("Q3 — Temporal & forecasting", fig3),
        ("Q4 — Spatial clustering", fig4),
    ]
    app.layout = html.Div(
        style={"fontFamily": "Arial, sans-serif", "maxWidth": "1200px", "margin": "auto"},
        children=[
            # Header: dataset name and team members (required by the grading rubric)
            html.H1(f"Dataset: {dataset_name}"),
            html.P("Team: " + " · ".join(members)),
            html.P("Programming for Data Science — ESILV A4 S7 — Final project"),
            dcc.Tabs([
                dcc.Tab(label=label, children=[dcc.Graph(figure=fig)]) for label, fig in tabs
            ]),
        ],
    )
    return app


# Function to launch the Dash server (in a browser tab or inside the Jupyter notebook)
# Input: app (dash.Dash) - application from create_dashboard; port (int); jupyter_mode (str) - "external", "inline" or "tab"
# Output: None (starts the web server)
def run_dashboard(app, port=8050, jupyter_mode="external"):
    try:
        # Inside Jupyter, Dash >= 2.11 can display the app inline or give a link to it
        app.run(port=port, debug=False, jupyter_mode=jupyter_mode)
    except TypeError:
        # Outside Jupyter (or older Dash), jupyter_mode is not accepted: run a normal server
        app.run(port=port, debug=False)


# Function to export a static HTML file of the dashboard as proof that it works (familyNameLeader_dashboard.html)
# Input: figs (list of plotly Figures) - the 4 query figures; output_path (str); members (list); dataset_name (str)
# Output: None (writes a self-contained interactive HTML file to disk)
def export_dashboard_html(figs, output_path, members=TEAM_MEMBERS, dataset_name=DATASET_NAME):
    titles = ["Q1 — Grouping", "Q2 — Frequent patterns / ML",
              "Q3 — Temporal & forecasting", "Q4 — Spatial clustering"]
    # Same header as the Dash app: dataset name + team members
    parts = [
        "<html><head><meta charset='utf-8'>",
        f"<title>{dataset_name} — Dashboard</title></head>",
        "<body style='font-family: Arial, sans-serif; max-width: 1200px; margin: auto'>",
        f"<h1>Dataset: {dataset_name}</h1>",
        f"<p>Team: {' · '.join(members)}</p>",
        "<p>Programming for Data Science — ESILV A4 S7 — Final project</p>",
    ]
    # Embed each figure; plotly.js is included once (first figure) so the file works offline
    for i, (title, fig) in enumerate(zip(titles, figs)):
        parts.append(f"<h2>{title}</h2>")
        parts.append(pio.to_html(fig, full_html=False, include_plotlyjs=(i == 0)))
    parts.append("</body></html>")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


# Main block to test Query 4 and the dashboard on their own (placeholders for Q1-Q3)
if __name__ == "__main__":
    # Step 1: Load the cleaned dataset produced by data_cleaning.py
    df_clean = load_data("archive/meteorite-landings-clean.csv")

    # Step 2: Query 4 — spatial clustering
    fig4, summary = query4_spatial(df_clean, eps_km=100, min_samples=50)
    print(summary.to_string(index=False))

    # Step 3: Placeholders until Q1-Q3 are delivered by Membre 1 and Membre 2
    fig1 = make_placeholder_figure("Query 1 — Grouping (Daiki4529)")
    fig2 = make_placeholder_figure("Query 2 — Frequent patterns (Viviengrl7503)")
    fig3 = make_placeholder_figure("Query 3 — Temporal & forecasting (Viviengrl7503)")

    # Step 4: Export the HTML proof, then launch the dashboard on http://127.0.0.1:8050
    export_dashboard_html([fig1, fig2, fig3, fig4], "dashboard_preview.html")
    app = create_dashboard(fig1, fig2, fig3, fig4)
    run_dashboard(app)
