
import sys
import os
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

from helpers import welch_test
from part_a import make_results


OUTPUT_DIR = os.path.join(PROJECT_DIR, "outputs")


# --------------------------------------------------
# HELPER: CREATE AGGREGATION TABLE
# --------------------------------------------------

def create_summary_table(df, group_column):
    """
    Aggregate orders by one column at a time.

    orders = count of rows
    on_time_pct = mean(on_time) * 100
    mean_delivery_min = mean(delivery_min)

    Sort worst performing group first.
    """

    table = (
        df.groupby(group_column)
        .agg(
            orders=("on_time", "size"),
            on_time_pct=("on_time", lambda x: x.mean() * 100),
            mean_delivery_min=("delivery_min", "mean")
        )
        .reset_index()
    )

    table = table.sort_values(
        by="on_time_pct",
        ascending=True
    ).reset_index(drop=True)

    return table


# --------------------------------------------------
# PART B: ANALYSIS
# --------------------------------------------------

def make_part_b_results():

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 1. Rebuild the clean dataset using Part A
    df = make_results()

    # 2. Create combined cluster and band cell
    df["cell"] = (
        df["cluster"].astype(str)
        + " | "
        + df["band"].astype(str)
    )

    # --------------------------------------------------
    # B.1 WHERE THE PROMISE BREAKS
    # --------------------------------------------------

    # Cell-level table
    cell_table = create_summary_table(df, "cell")

    # Keep cells with at least 150 orders
    cell_table = cell_table[
        cell_table["orders"] >= 150
    ].reset_index(drop=True)

    # Other summary tables
    band_table = create_summary_table(df, "band")

    category_table = create_summary_table(df, "category")

    cluster_table = create_summary_table(df, "cluster")

    # Save CSV files with exact column ordering
    cell_table = cell_table[
        ["cell", "orders", "on_time_pct", "mean_delivery_min"]
    ]

    band_table = band_table[
        ["band", "orders", "on_time_pct", "mean_delivery_min"]
    ]

    category_table = category_table[
        ["category", "orders", "on_time_pct", "mean_delivery_min"]
    ]

    cluster_table = cluster_table[
        ["cluster", "orders", "on_time_pct", "mean_delivery_min"]
    ]

    cell_table.to_csv(
        os.path.join(OUTPUT_DIR, "part_b_cell_table.csv"),
        index=False
    )

    band_table.to_csv(
        os.path.join(OUTPUT_DIR, "part_b_band_table.csv"),
        index=False
    )

    category_table.to_csv(
        os.path.join(OUTPUT_DIR, "part_b_category_table.csv"),
        index=False
    )

    cluster_table.to_csv(
        os.path.join(OUTPUT_DIR, "part_b_cluster_table.csv"),
        index=False
    )

    # --------------------------------------------------
    # IDENTIFY THREE BOTTLENECK CELLS
    # --------------------------------------------------

    if len(cell_table) < 4:
        raise ValueError(
            "At least four cells with 150 or more orders are required."
        )

    bottlenecks = cell_table.head(3)

    fourth_lowest = cell_table.iloc[3]

    bottleneck_1 = bottlenecks.iloc[0]["cell"]
    bottleneck_2 = bottlenecks.iloc[1]["cell"]
    bottleneck_3 = bottlenecks.iloc[2]["cell"]

    bottleneck_1_on_time_pct = float(
        bottlenecks.iloc[0]["on_time_pct"]
    )

    bottleneck_2_on_time_pct = float(
        bottlenecks.iloc[1]["on_time_pct"]
    )

    bottleneck_3_on_time_pct = float(
        bottlenecks.iloc[2]["on_time_pct"]
    )

    fourth_lowest_cell = fourth_lowest["cell"]

    fourth_lowest_on_time_pct = float(
        fourth_lowest["on_time_pct"]
    )

    bottleneck_cells = bottlenecks["cell"].tolist()

    # Number of clean orders in the three bottleneck cells
    bottleneck_mask = df["cell"].isin(bottleneck_cells)

    bottleneck_orders = int(bottleneck_mask.sum())

    # --------------------------------------------------
    # LOWEST BAND, CATEGORY AND CLUSTER
    # --------------------------------------------------

    lowest_band = band_table.iloc[0]["band"]

    lowest_band_on_time_pct = float(
        band_table.iloc[0]["on_time_pct"]
    )

    lowest_category = category_table.iloc[0]["category"]

    lowest_category_on_time_pct = float(
        category_table.iloc[0]["on_time_pct"]
    )

    lowest_cluster = cluster_table.iloc[0]["cluster"]

    lowest_cluster_on_time_pct = float(
        cluster_table.iloc[0]["on_time_pct"]
    )

    # --------------------------------------------------
    # B.2 WELCH STATISTICAL TESTS
    # --------------------------------------------------

    # Test 1:
    # H0: mean(other orders) >= mean(bottleneck orders)
    # H1: mean(other orders) < mean(bottleneck orders)

    a1 = df.loc[
        ~bottleneck_mask, "delivery_min"
    ]

    b1 = df.loc[
        bottleneck_mask, "delivery_min"
    ]

    test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p_one_tail = (
        welch_test(a1, b1)
    )

    test1_reject_h0 = (
        "yes" if test1_p_one_tail < 0.05 else "no"
    )

    # Test 2:
    # H0: mean(Thane) >= mean(Powai)
    # H1: mean(Thane) < mean(Powai)

    a2 = df.loc[
        df["cluster"] == "Thane", "delivery_min"
    ]

    b2 = df.loc[
        df["cluster"] == "Powai", "delivery_min"
    ]

    if len(a2) < 2 or len(b2) < 2:
        raise ValueError(
            "Insufficient Thane or Powai orders for Welch test."
        )

    test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p_one_tail = (
        welch_test(a2, b2)
    )

    test2_reject_h0 = (
        "yes" if test2_p_one_tail < 0.05 else "no"
    )

    # --------------------------------------------------
    # SAVE RESULTS IN EXACT REQUIRED ORDER
    # --------------------------------------------------

    results = [
        ("cells_with_150_or_more", len(cell_table)),

        ("bottleneck_1", bottleneck_1),
        ("bottleneck_1_on_time_pct", bottleneck_1_on_time_pct),

        ("bottleneck_2", bottleneck_2),
        ("bottleneck_2_on_time_pct", bottleneck_2_on_time_pct),

        ("bottleneck_3", bottleneck_3),
        ("bottleneck_3_on_time_pct", bottleneck_3_on_time_pct),

        ("fourth_lowest_cell", fourth_lowest_cell),
        ("fourth_lowest_on_time_pct", fourth_lowest_on_time_pct),

        ("lowest_band", lowest_band),
        ("lowest_band_on_time_pct", lowest_band_on_time_pct),

        ("lowest_category", lowest_category),
        ("lowest_category_on_time_pct", lowest_category_on_time_pct),

        ("lowest_cluster", lowest_cluster),
        ("lowest_cluster_on_time_pct", lowest_cluster_on_time_pct),

        ("bottleneck_orders", bottleneck_orders),

        ("test1_mean_a", test1_mean_a),
        ("test1_mean_b", test1_mean_b),
        ("test1_t", test1_t),
        ("test1_df", test1_df),
        ("test1_p_one_tail", test1_p_one_tail),
        ("test1_reject_h0", test1_reject_h0),

        ("test2_mean_a", test2_mean_a),
        ("test2_mean_b", test2_mean_b),
        ("test2_t", test2_t),
        ("test2_df", test2_df),
        ("test2_p_one_tail", test2_p_one_tail),
        ("test2_reject_h0", test2_reject_h0)
    ]

    results_path = os.path.join(
        OUTPUT_DIR, "part_b_results.txt"
    )

    with open(results_path, "w", encoding="utf-8") as f:
        for key, value in results:
            f.write(f"{key} = {value}\n")

    # Display results
    print("\n========== PART B RESULTS ==========\n")

    for key, value in results:
        print(f"{key} = {value}")

    print("\n========== OUTPUT FILES ==========")

    print("part_b_results.txt")
    print("part_b_cell_table.csv")
    print("part_b_band_table.csv")
    print("part_b_category_table.csv")
    print("part_b_cluster_table.csv")


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":
    make_part_b_results()
