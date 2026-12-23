
import sys
import os
import numpy as np
import pandas as pd

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

CODE_DIR = os.path.join(PROJECT_DIR, "code")

sys.path.insert(0, PROJECT_DIR)
sys.path.insert(0, CODE_DIR)

from helpers import ols_report
from part_a import make_results

OUTPUT_DIR = os.path.join(PROJECT_DIR, "outputs")


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def calculate_r2(y, predictions):
    """Calculate coefficient of determination (R-squared)."""

    y = np.asarray(y, dtype=float)
    predictions = np.asarray(predictions, dtype=float)

    ss_res = np.sum((y - predictions) ** 2)
    ss_total = np.sum((y - np.mean(y)) ** 2)

    return 1 - (ss_res / ss_total)


def get_ols_table(df, predictors, outcome):
    """
    Fit OLS using helpers.py.

    ols_report returns:
    (table, r2, n)
    """

    table, r2, n = ols_report(
        df[predictors],
        df[outcome]
    )

    table = table.copy()

    # Convert index into term column
    table = table.reset_index()

    # Rename index column
    table = table.rename(
        columns={"index": "term"}
    )

    table = table[
        ["term", "coef", "std_err", "t", "p_value"]
    ]

    return table, float(r2), int(n)

def get_r2(df, predictors, outcome, coefficients):
    """Calculate R-squared using fitted OLS coefficients."""

    X = df[predictors].astype(float).to_numpy()

    X = np.column_stack([
        np.ones(len(X)),
        X
    ])

    y = df[outcome].astype(float).to_numpy()

    predictions = X @ coefficients

    return calculate_r2(y, predictions)


def get_coefficient(table, term):
    """Return coefficient for a particular term."""

    values = table.loc[
        table["term"] == term, "coef"
    ]

    if values.empty:
        raise ValueError(f"Coefficient not found: {term}")

    return float(values.iloc[0])


def get_p_value(table, term):
    """Return p-value for a particular term."""

    values = table.loc[
        table["term"] == term, "p_value"
    ]

    if values.empty:
        raise ValueError(f"P-value not found: {term}")

    return float(values.iloc[0])


def make_prediction(row, coefficients):
    """
    Calculate predicted delivery time for one order.

    Intercept + coefficient * predictor value.
    """

    prediction = coefficients["intercept"]

    prediction += coefficients["items"] * row["items"]

    prediction += (
        coefficients["distance_km"] * row["distance_km"]
    )

    prediction += (
        coefficients["evening_peak"] * row["evening_peak"]
    )

    prediction += (
        coefficients["fruits_veg"] * row["fruits_veg"]
    )

    return prediction


# --------------------------------------------------
# PART C: MAIN ANALYSIS
# --------------------------------------------------

def make_part_c_results():

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # --------------------------------------------------
    # 1. LOAD CLEANED DATA FROM PART A
    # --------------------------------------------------

    df = make_results()

    outcome = "delivery_min"

    # Candidate predictors
    full_predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg",
        "riders_per_open_order"
    ]

    # Final predictors after dropping riders_per_open_order
    final_predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg"
    ]

    # Validate required columns
    required_columns = full_predictors + [outcome, "cluster"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # --------------------------------------------------
    # C.1 CHECK MULTICOLLINEARITY
    # --------------------------------------------------

    correlation_matrix = df[full_predictors].corr()

    corr_riders_evening_peak = float(
        correlation_matrix.loc[
            "riders_per_open_order", "evening_peak"
        ]
    )

    corr_items_distance = float(
        correlation_matrix.loc[
            "items", "distance_km"
        ]
    )

    print("\n========== CORRELATION MATRIX ==========")
    print(correlation_matrix)

    # --------------------------------------------------
    # FULL MODEL: ALL FIVE PREDICTORS
    # --------------------------------------------------

    full_table, full_model_r2, full_model_n = get_ols_table(
    df,
    full_predictors,
    outcome
    )

    full_coefficients = np.array([
        get_coefficient(full_table, "intercept"),
        get_coefficient(full_table, "items"),
        get_coefficient(full_table, "distance_km"),
        get_coefficient(full_table, "evening_peak"),
        get_coefficient(full_table, "fruits_veg"),
        get_coefficient(full_table, "riders_per_open_order")
    ])

    full_model_r2 = get_r2(
        df,
        full_predictors,
        outcome,
        full_coefficients
    )

    full_model_coef_evening_peak = get_coefficient(
        full_table, "evening_peak"
    )

    full_model_coef_riders = get_coefficient(
        full_table, "riders_per_open_order"
    )

    # --------------------------------------------------
    # FINAL MODEL: FOUR PREDICTORS
    # --------------------------------------------------

    final_table, model_r2, model_n = get_ols_table(
    df,
    final_predictors,
    outcome
    )

    # Ensure exact row order
    required_terms = [
        "intercept",
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg"
    ]

    final_table = (
        final_table.set_index("term")
        .loc[required_terms]
        .reset_index()
    )

    # Extract final coefficients
    coefficients = {
        term: get_coefficient(final_table, term)
        for term in required_terms
    }

    model_n = len(df)

    # Calculate final model R-squared
    final_coefficients_array = np.array([
        coefficients["intercept"],
        coefficients["items"],
        coefficients["distance_km"],
        coefficients["evening_peak"],
        coefficients["fruits_veg"]
    ])

    model_r2 = get_r2(
        df,
        final_predictors,
        outcome,
        final_coefficients_array
    )

    # Save regression table with exact headers and ordering
    regression_path = os.path.join(
        OUTPUT_DIR, "part_c_regression.csv"
    )

    final_table.to_csv(
        regression_path,
        index=False
    )

    # --------------------------------------------------
    # C.2 SIZE THE THREE OPERATIONAL FIXES
    # --------------------------------------------------

    evening_peak_orders = int(df["evening_peak"].sum())

    fruits_veg_orders = int(df["fruits_veg"].sum())

    # Fix 1: Evening peak capacity
    evening_peak_capacity = (
        coefficients["evening_peak"]
        * evening_peak_orders
    )

    # Fix 2: Fruits and vegetables picking
    fruits_veg_picking = (
        coefficients["fruits_veg"]
        * fruits_veg_orders
    )

    # Fix 3: Reduce average distance by 0.5 km
    shorter_radius_0_5km = (
        coefficients["distance_km"]
        * 0.5
        * model_n
    )

    fixes = [
        (
            "evening_peak_capacity",
            float(evening_peak_capacity)
        ),
        (
            "fruits_veg_picking",
            float(fruits_veg_picking)
        ),
        (
            "shorter_radius_0_5km",
            float(shorter_radius_0_5km)
        )
    ]

    # Rank by estimated minutes saved, largest first
    fixes = sorted(
        fixes,
        key=lambda x: x[1],
        reverse=True
    )

    # --------------------------------------------------
    # RESIDUAL ANALYSIS BY CLUSTER
    # --------------------------------------------------

    # Calculate prediction for every clean order
    df["prediction"] = df.apply(
        lambda row: make_prediction(row, coefficients),
        axis=1
    )

    # Residual = actual - predicted
    df["residual"] = (
        df["delivery_min"] - df["prediction"]
    )

    residual_table = (
        df.groupby("cluster")
        .agg(
            residual=("residual", "mean")
        )
        .reset_index()
        .sort_values(
            by="residual",
            ascending=False
        )
        .reset_index(drop=True)
    )

    # Save residual table
    residual_path = os.path.join(
        OUTPUT_DIR,
        "part_c_residual_by_cluster.csv"
    )

    residual_table.to_csv(
        residual_path,
        index=False
    )

    # Flag clusters with mean residual above +0.5 minutes
    flagged_clusters = sorted(
        residual_table.loc[
            residual_table["residual"] > 0.5,
            "cluster"
        ].tolist()
    )

    clusters_flagged_residual_gt_0_5 = (
        "; ".join(flagged_clusters)
        if flagged_clusters
        else "none"
    )

    top_residual_cluster = residual_table.iloc[0]["cluster"]

    top_residual_cluster_mean = float(
        residual_table.iloc[0]["residual"]
    )

    # --------------------------------------------------
    # SAVE ALL RESULTS IN REQUIRED ORDER
    # --------------------------------------------------

    results = [

        ("corr_riders_evening_peak", corr_riders_evening_peak),

        ("corr_items_distance", corr_items_distance),

        ("full_model_r2", full_model_r2),

        ("full_model_coef_evening_peak",
         full_model_coef_evening_peak),

        ("full_model_coef_riders",
         full_model_coef_riders),

        ("model_n", model_n),

        ("model_r2", model_r2),

        ("coef_intercept", coefficients["intercept"]),
        ("p_intercept", get_p_value(final_table, "intercept")),

        ("coef_items", coefficients["items"]),
        ("p_items", get_p_value(final_table, "items")),

        ("coef_distance_km", coefficients["distance_km"]),
        ("p_distance_km", get_p_value(final_table, "distance_km")),

        ("coef_evening_peak", coefficients["evening_peak"]),
        ("p_evening_peak", get_p_value(final_table, "evening_peak")),

        ("coef_fruits_veg", coefficients["fruits_veg"]),
        ("p_fruits_veg", get_p_value(final_table, "fruits_veg")),

        ("fix_rank_1", fixes[0][0]),
        ("fix_rank_1_minutes_saved", fixes[0][1]),

        ("fix_rank_2", fixes[1][0]),
        ("fix_rank_2_minutes_saved", fixes[1][1]),

        ("fix_rank_3", fixes[2][0]),
        ("fix_rank_3_minutes_saved", fixes[2][1]),

        ("clusters_flagged_residual_gt_0_5",
         clusters_flagged_residual_gt_0_5),

        ("top_residual_cluster", top_residual_cluster),

        ("top_residual_cluster_mean",
         top_residual_cluster_mean)
    ]

    # Write results text file
    results_path = os.path.join(
        OUTPUT_DIR,
        "part_c_results.txt"
    )

    with open(
        results_path,
        "w",
        encoding="utf-8"
    ) as f:

        for key, value in results:
            f.write(f"{key} = {value}\n")

    # --------------------------------------------------
    # DISPLAY RESULTS
    # --------------------------------------------------

    print("\n========== PART C RESULTS ==========\n")

    for key, value in results:
        print(f"{key} = {value}")

    print("\n========== FINAL REGRESSION TABLE ==========")
    print(final_table.to_string(index=False))

    print("\n========== CLUSTER RESIDUALS ==========")
    print(residual_table.to_string(index=False))

    print("\n========== OUTPUT FILES ==========")
    print("part_c_results.txt")
    print("part_c_regression.csv")
    print("part_c_residual_by_cluster.csv")


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":
    make_part_c_results()
