# Member 2 (Viviengrl7503) — Query 2 (Frequent Pattern Mining) & Query 3 (Temporal Analysis & Forecasting)
# Follows the coding conventions required by Final_project.pdf:
# - All logic organized into documented functions (# Function / # Input / # Output)
# - Query functions return Plotly figures (fig2, fig3) for direct integration into Member 3's Dash dashboard

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from mlxtend.frequent_patterns import association_rules, fpgrowth
from mlxtend.preprocessing import TransactionEncoder
from scipy.optimize import minimize
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

from data_cleaning import clean_data, load_data


# Function to group raw meteorite classification strings into broad scientific families
# Input: recclass (str) - the detailed meteorite classification (e.g., 'L6', 'Iron, IIIAB')
# Output: family (str) - the simplified meteorite family label
def map_meteorite_family(recclass):
    # Convert to string and strip whitespace to avoid formatting issues
    rc = str(recclass).strip()
    # Ordinary chondrites make up the vast majority of meteorites (L, H, LL groups)
    if rc.startswith("LL"):
        return "Class_Ordinary_LL"
    if rc.startswith("L"):
        return "Class_Ordinary_L"
    if rc.startswith("H"):
        return "Class_Ordinary_H"
    # Carbonaceous chondrites (CI, CM, CO, CV, CK, CR, etc.)
    if rc.startswith("C"):
        return "Class_Carbonaceous"
    # Iron meteorites
    if "Iron" in rc:
        return "Class_Iron"
    # All other rare classes (achondrites, stony-irons, enstatites, etc.)
    return "Class_Other"


# Function to discretize meteorite attributes into transaction lists for frequent pattern mining
# Input: df (pd.DataFrame) - the cleaned meteorite landings dataframe
# Output: encoded_df (pd.DataFrame) - one-hot encoded boolean transaction matrix
def build_pattern_transactions(df):
    # Work on a copy to keep the input dataframe untouched
    temp = df.copy()

    # Simplify meteorite classes into interpretable scientific families
    temp["family_item"] = temp["recclass"].apply(map_meteorite_family)

    # Discretize meteorite mass (in grams) into 4 domain-meaningful weight buckets
    temp["mass_item"] = pd.cut(
        temp["mass"],
        bins=[0, 10, 100, 1000, np.inf],
        labels=["Mass_Tiny(<10g)", "Mass_Small(10-100g)", "Mass_Medium(100g-1kg)", "Mass_Heavy(>1kg)"],
    ).astype(str)

    # Discretize discovery year into historical eras (1975 marks large-scale Antarctic expeditions)
    temp["era_item"] = pd.cut(
        temp["year"],
        bins=[-np.inf, 1974, 1995, np.inf],
        labels=["Era_Pre1975", "Era_1975_1995", "Era_Post1995"],
    ).astype(str)

    # Categorize latitude into 3 major geographic zones (Antarctica dominates meteorite recoveries)
    temp["region_item"] = np.where(
        temp["reclat"] < -60,
        "Region_Antarctica",
        np.where(temp["reclat"] >= 0, "Region_Northern_Hemisphere", "Region_Southern_NonAntarctic"),
    )

    # Prefix fall status so every item in a transaction is self-explanatory
    temp["fall_item"] = "Status_" + temp["fall"].astype(str)

    # Assemble each row into a transaction list of 5 categorical items
    item_cols = ["family_item", "mass_item", "era_item", "region_item", "fall_item"]
    transactions = temp[item_cols].values.tolist()

    # One-hot encode transactions into a boolean matrix required by mlxtend FP-Growth
    te = TransactionEncoder()
    encoded_array = te.fit(transactions).transform(transactions)
    encoded_df = pd.DataFrame(encoded_array, columns=te.columns_)
    return encoded_df


# Function to run Query 2: Frequent Pattern Mining (FP-Growth + Association Rules) and build Plotly figure
# Input: df (pd.DataFrame) - cleaned meteorite dataframe; min_support (float); min_confidence (float)
# Output: (fig2, rules_df) - Plotly scatter figure of top association rules and rules DataFrame
def query2_frequent_patterns(df, min_support=0.05, min_confidence=0.60):
    # Step 1: Build one-hot encoded transaction matrix
    encoded_df = build_pattern_transactions(df)

    # Step 2: Mine frequent itemsets using FP-Growth (faster than Apriori on 30k+ rows)
    frequent_itemsets = fpgrowth(encoded_df, min_support=min_support, use_colnames=True)

    # Step 3: Extract association rules filtered by confidence and meaningful lift (> 1.05)
    rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=min_confidence)
    rules = rules[rules["lift"] > 1.05].copy()

    # Format frozensets into readable strings for hover tooltips and display
    rules["antecedents_str"] = rules["antecedents"].apply(lambda s: " + ".join(sorted(list(s))))
    rules["consequents_str"] = rules["consequents"].apply(lambda s: " + ".join(sorted(list(s))))
    rules["rule_label"] = rules["antecedents_str"] + "  -->  " + rules["consequents_str"]

    # Sort rules by lift (strength of association) and keep top 20 for a clean visualization
    rules = rules.sort_values(by=["lift", "confidence"], ascending=False).reset_index(drop=True)
    top_rules = rules.head(20).copy()

    # Build an interactive Plotly scatter plot: Support vs Confidence, colored & sized by Lift
    fig2 = px.scatter(
        top_rules,
        x="support",
        y="confidence",
        size="lift",
        color="lift",
        hover_name="rule_label",
        hover_data={
            "support": ":.3f",
            "confidence": ":.3f",
            "lift": ":.2f",
            "antecedents_str": False,
            "consequents_str": False,
        },
        color_continuous_scale="Viridis",
        title="Query 2 — Top 20 Meteorite Association Rules (FP-Growth: Support vs Confidence & Lift)",
        labels={
            "support": "Support (fraction of all meteorites)",
            "confidence": "Confidence P(Consequent | Antecedent)",
            "lift": "Lift",
        },
    )

    # Annotate the top 3 strongest rules directly on the chart for immediate readability
    for i in range(min(3, len(top_rules))):
        row = top_rules.iloc[i]
        fig2.add_annotation(
            x=row["support"],
            y=row["confidence"],
            text=f"#{i + 1}: Lift {row['lift']:.2f}",
            showarrow=True,
            arrowhead=2,
            ax=25,
            ay=-25 - (i * 15),
            font=dict(size=10),
        )

    fig2.update_layout(
        template="plotly_white",
        height=520,
        margin=dict(l=60, r=40, t=70, b=60),
    )
    return fig2, rules


# Function to fit Holt's Linear Trend (Double Exponential Smoothing) on a 1D time series
# Input: series (np.ndarray) - training values; horizon (int) - number of future steps to forecast
# Output: (fitted, forecast, params) - in-sample fitted values, out-of-sample forecast, and (alpha, beta)
def fit_holt_linear_trend(series, horizon):
    # Internal helper to compute Holt's level/trend recursion for given smoothing parameters
    def holt_recursion(alpha, beta):
        n = len(series)
        level = np.zeros(n)
        trend = np.zeros(n)
        fitted = np.zeros(n)
        # Initialize level at first observation and trend as initial slope
        level[0] = series[0]
        trend[0] = series[1] - series[0] if n > 1 else 0.0
        fitted[0] = level[0]
        for t in range(1, n):
            fitted[t] = level[t - 1] + trend[t - 1]
            level[t] = alpha * series[t] + (1 - alpha) * (level[t - 1] + trend[t - 1])
            trend[t] = beta * (level[t] - level[t - 1]) + (1 - beta) * trend[t - 1]
        return fitted, level[-1], trend[-1]

    # Objective function: minimize training MSE over alpha and beta in [0.01, 0.99]
    def loss_fn(params):
        alpha, beta = params
        fitted, _, _ = holt_recursion(alpha, beta)
        return float(np.mean((series[1:] - fitted[1:]) ** 2))

    # Optimize smoothing parameters using L-BFGS-B bounded optimization
    res = minimize(loss_fn, x0=[0.3, 0.1], bounds=[(0.01, 0.99), (0.01, 0.99)], method="L-BFGS-B")
    best_alpha, best_beta = float(res.x[0]), float(res.x[1])

    # Compute final fitted curve and multi-step forecast (clamped at >= 0 since counts cannot be negative)
    fitted, last_level, last_trend = holt_recursion(best_alpha, best_beta)
    steps = np.arange(1, horizon + 1)
    forecast = np.maximum(0.0, last_level + steps * last_trend)
    return fitted, forecast, (best_alpha, best_beta)


# Function to fit an Autoregressive Ridge Regression model with lag features and linear time trend
# Input: years (np.ndarray); counts (np.ndarray); split_idx (int); n_lags (int); future_steps (int)
# Output: (test_preds, future_preds) - predictions on the test split and recursive future forecast
def fit_ar_ridge_forecast(years, counts, split_idx, n_lags=3, future_steps=9):
    # Build supervised lag matrix [year, y(t-1), y(t-2), ..., y(t-n_lags)] on the training window
    X_train, y_train = [], []
    for t in range(n_lags, split_idx):
        lags = [counts[t - k] for k in range(1, n_lags + 1)]
        X_train.append([years[t]] + lags)
        y_train.append(counts[t])

    # Fit regularized Ridge regression to prevent overfitting on volatile annual counts
    model = Ridge(alpha=10.0)
    model.fit(np.array(X_train), np.array(y_train))

    # Generate recursive multi-step predictions over the test period
    history = list(counts[:split_idx])
    test_preds = []
    for t in range(split_idx, len(counts)):
        lags = [history[-k] for k in range(1, n_lags + 1)]
        pred = max(0.0, float(model.predict(np.array([[years[t]] + lags]))[0]))
        test_preds.append(pred)
        history.append(pred)

    # Refit on the full historical series (1970-2011) before forecasting future years
    X_full, y_full = [], []
    for t in range(n_lags, len(counts)):
        lags = [counts[t - k] for k in range(1, n_lags + 1)]
        X_full.append([years[t]] + lags)
        y_full.append(counts[t])
    model.fit(np.array(X_full), np.array(y_full))

    # Generate recursive future forecast beyond the last observed complete year
    full_history = list(counts)
    last_year = int(years[-1])
    future_preds = []
    for step in range(1, future_steps + 1):
        lags = [full_history[-k] for k in range(1, n_lags + 1)]
        pred = max(0.0, float(model.predict(np.array([[last_year + step] + lags]))[0]))
        future_preds.append(pred)
        full_history.append(pred)

    return np.array(test_preds), np.array(future_preds)


# Function to run Query 3: Temporal Analysis & Forecasting on annual meteorite landings
# Input: df (pd.DataFrame) - cleaned meteorite dataframe; start_year (int); end_year (int); forecast_years (int)
# Output: (fig3, metrics_dict) - Plotly temporal forecast figure and dictionary of evaluation metrics
def query3_temporal_forecast(df, start_year=1970, end_year=2011, forecast_years=9):
    # Filter to complete modern reporting years (2012-2013 are incomplete in the NASA dump; pre-1970 is sparse)
    df_period = df[(df["year"] >= start_year) & (df["year"] <= end_year)].copy()

    # Aggregate annual counts and ensure every year in the range is present
    annual = (
        df_period.groupby("year")
        .size()
        .reindex(range(start_year, end_year + 1), fill_value=0)
        .reset_index()
    )
    annual.columns = ["year", "count"]
    # Compute 5-year rolling average to highlight the underlying trend amidst expedition spikes
    annual["rolling_5y"] = annual["count"].rolling(window=5, min_periods=1).mean()

    years = annual["year"].values
    counts = annual["count"].values.astype(float)

    # Strict chronological train/test split: Train = 1970-2005, Test = 2006-2011 (6 years)
    test_size = 6
    split_idx = len(counts) - test_size
    train_counts = counts[:split_idx]
    test_years = years[split_idx:]
    test_counts = counts[split_idx:]

    # Model 1: Holt's Linear Trend (Double Exponential Smoothing)
    _, holt_test_pred, holt_params = fit_holt_linear_trend(train_counts, horizon=test_size)
    holt_mae = mean_absolute_error(test_counts, holt_test_pred)
    holt_rmse = root_mean_squared_error(test_counts, holt_test_pred)

    # Model 2: Autoregressive AR(3) + Trend Ridge Regression
    ridge_test_pred, ridge_future_pred = fit_ar_ridge_forecast(
        years, counts, split_idx=split_idx, n_lags=3, future_steps=forecast_years
    )
    ridge_mae = mean_absolute_error(test_counts, ridge_test_pred)
    ridge_rmse = root_mean_squared_error(test_counts, ridge_test_pred)

    # Refit Holt on full 1970-2011 series to produce future forecast for comparison
    holt_fitted_full, holt_future_pred, holt_full_params = fit_holt_linear_trend(counts, horizon=forecast_years)

    # Select the best-performing model on the chronological test set (lowest RMSE)
    if ridge_rmse <= holt_rmse:
        best_model_name = "AR(3) + Trend Ridge"
        best_test_pred = ridge_test_pred
        best_future_pred = ridge_future_pred
        best_rmse = ridge_rmse
        best_mae = ridge_mae
    else:
        best_model_name = "Holt's Linear Trend"
        best_test_pred = holt_test_pred
        best_future_pred = holt_future_pred
        best_rmse = holt_rmse
        best_mae = holt_mae

    # Build 95% confidence band around the future forecast using test residual standard deviation
    future_years = np.arange(end_year + 1, end_year + 1 + forecast_years)
    residual_std = float(np.std(test_counts - best_test_pred))
    upper_bound = best_future_pred + 1.96 * residual_std
    lower_bound = np.maximum(0.0, best_future_pred - 1.96 * residual_std)

    # Create interactive Plotly time-series & forecast figure
    fig3 = go.Figure()

    # Historical annual meteorite counts
    fig3.add_trace(
        go.Scatter(
            x=years,
            y=counts,
            mode="lines+markers",
            name="Annual Landings (Observed)",
            line=dict(color="#1f77b4", width=2),
            marker=dict(size=5),
        )
    )

    # 5-year rolling average trend line
    fig3.add_trace(
        go.Scatter(
            x=years,
            y=annual["rolling_5y"],
            mode="lines",
            name="5-Year Rolling Average",
            line=dict(color="#2ca02c", width=2.5, dash="dot"),
        )
    )

    # Test-period validation predictions for both models
    fig3.add_trace(
        go.Scatter(
            x=test_years,
            y=ridge_test_pred,
            mode="lines+markers",
            name=f"AR(3) Ridge (Test RMSE={ridge_rmse:.1f})",
            line=dict(color="#ff7f0e", width=2, dash="dash"),
        )
    )
    fig3.add_trace(
        go.Scatter(
            x=test_years,
            y=holt_test_pred,
            mode="lines+markers",
            name=f"Holt Linear (Test RMSE={holt_rmse:.1f})",
            line=dict(color="#9467bd", width=2, dash="dashdot"),
        )
    )

    # Future forecast line from the best model
    fig3.add_trace(
        go.Scatter(
            x=future_years,
            y=best_future_pred,
            mode="lines+markers",
            name=f"Forecast 2012-2020 ({best_model_name})",
            line=dict(color="#d62728", width=3),
            marker=dict(size=7, symbol="diamond"),
        )
    )

    # Shaded 95% prediction interval for the future forecast
    fig3.add_trace(
        go.Scatter(
            x=np.concatenate([future_years, future_years[::-1]]),
            y=np.concatenate([upper_bound, lower_bound[::-1]]),
            fill="toself",
            fillcolor="rgba(214, 39, 40, 0.15)",
            line=dict(color="rgba(255,255,255,0)"),
            hoverinfo="skip",
            showlegend=True,
            name="95% Forecast Interval",
        )
    )

    # Mark the train/test chronological split boundary
    fig3.add_vline(
        x=years[split_idx - 1],
        line_width=1.5,
        line_dash="dash",
        line_color="gray",
        annotation_text="Train/Test Split (2005)",
        annotation_position="top left",
    )

    fig3.update_layout(
        title=f"Query 3 — Annual Meteorite Landings (1970–2011) & Forecast (2012–2020) | Best: {best_model_name}",
        xaxis_title="Year",
        yaxis_title="Number of Meteorites Recorded",
        template="plotly_white",
        hovermode="x unified",
        height=520,
        legend=dict(orientation="h", yanchor="bottom", y=-0.30, xanchor="center", x=0.5),
        margin=dict(l=60, r=40, t=70, b=110),
    )

    metrics = {
        "best_model": best_model_name,
        "best_mae": round(float(best_mae), 2),
        "best_rmse": round(float(best_rmse), 2),
        "holt_mae": round(float(holt_mae), 2),
        "holt_rmse": round(float(holt_rmse), 2),
        "holt_alpha_beta": (round(holt_full_params[0], 3), round(holt_full_params[1], 3)),
        "ridge_mae": round(float(ridge_mae), 2),
        "ridge_rmse": round(float(ridge_rmse), 2),
        "forecast_df": pd.DataFrame(
            {
                "year": future_years,
                "forecast": np.round(best_future_pred, 1),
                "lower_95": np.round(lower_bound, 1),
                "upper_95": np.round(upper_bound, 1),
            }
        ),
    }
    return fig3, metrics


# Main block to test Member 2's queries end-to-end
if __name__ == "__main__":
    # Load and clean the dataset using the shared cleaning module
    raw_df = load_data("archive/meteorite-landings.csv")
    df_clean = clean_data(raw_df)

    # Execute Query 2: Frequent Pattern Mining
    fig2, rules_df = query2_frequent_patterns(df_clean)
    print("\n=== Query 2: Top 10 Association Rules ===")
    print(rules_df[["rule_label", "support", "confidence", "lift"]].head(10).to_string(index=False))

    # Execute Query 3: Temporal Analysis & Forecasting
    fig3, metrics = query3_temporal_forecast(df_clean)
    print("\n=== Query 3: Temporal Forecasting Metrics (Test 2006-2011) ===")
    print(f"Best Model: {metrics['best_model']}")
    print(f"AR(3) Ridge -> MAE: {metrics['ridge_mae']} | RMSE: {metrics['ridge_rmse']}")
    print(f"Holt Linear -> MAE: {metrics['holt_mae']} | RMSE: {metrics['holt_rmse']} | alpha/beta: {metrics['holt_alpha_beta']}")
    print("\nForecast (2012-2020):")
    print(metrics["forecast_df"].to_string(index=False))
