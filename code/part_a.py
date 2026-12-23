import sys
import os
import pandas as pd

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

sys.path.insert(0, PROJECT_DIR)

from helpers import load_csv, fmt

DATA_PATH = os.path.join(PROJECT_DIR, "data", "orders_raw.csv")
OUTPUT_DIR = os.path.join(PROJECT_DIR, "outputs")
RESULT_PATH = os.path.join(OUTPUT_DIR, "part_a_results.txt")


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def drop_exact_duplicates(df):
    """Remove exact duplicate rows, keeping the first."""
    return df.drop_duplicates(keep="first").copy()


def count_distinct(series):
    """Count distinct non-blank values."""
    return series.dropna().nunique()


def standardise_cluster(value):
    if pd.isna(value):
        return value

    value = str(value).strip().lower()

    cluster_mapping = {
        "andheri": "Andheri",
        "andheri w": "Andheri",
        "powai": "Powai",
        "thane": "Thane",
        "koramangala": "Koramangala",
        "kormangala": "Koramangala",
        "whitefield": "Whitefield",
        "white field": "Whitefield",
        "hsr": "HSR Layout",
        "hsr layout": "HSR Layout"
    }

    return cluster_mapping.get(value, value.title())


def standardise_category(value):
    if pd.isna(value):
        return value

    return (
        str(value)
        .strip()
        .lower()
        .replace("and", "&")
        .title()
    )


def get_order_hour(timestamp):
    return int(str(timestamp)[11:13])


def get_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 14:
        return "Lunch"
    elif 15 <= hour <= 18:
        return "Afternoon"
    elif 19 <= hour <= 22:
        return "Evening"
    else:
        return "Other"


# --------------------------------------------------
# PART A: LOAD, FINGERPRINT AND CLEAN
# --------------------------------------------------

def make_fingerprint(df):
    return [
        f"orders_raw.csv rows = {len(df)}",
        f"sum of items = {df['items'].sum()}",
        f"sum of store_id = {df['store_id'].sum()}"
    ]


def make_results():

    # 1. Load raw data
    df = load_csv(DATA_PATH)

    raw_rows = len(df)

    # Fingerprint
    fingerprint_lines = make_fingerprint(df)

    # 2. Remove exact duplicates
    df = drop_exact_duplicates(df)

    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows - rows_after_dedupe

    # 3. Count defects BEFORE replacements
    blank_delivery_min = int(df["delivery_min"].isna().sum())

    impossible_delivery = int(
        (df["delivery_min"] > 90).sum()
    )

    impossible_distance = int(
        (df["distance_km"] > 10).sum()
    )

    distinct_cluster_spellings_before = count_distinct(
        df["cluster"]
    )

    distinct_category_spellings_before = count_distinct(
        df["category"]
    )

    # 4. Standardise text
    df["cluster"] = df["cluster"].map(standardise_cluster)

    df["category"] = df["category"].map(standardise_category)

    distinct_cluster_after = count_distinct(df["cluster"])
    distinct_category_after = count_distinct(df["category"])

    # 5. Replace impossible values with original valid medians
    valid_delivery = df.loc[
        df["delivery_min"] <= 90, "delivery_min"
    ]

    valid_distance = df.loc[
        df["distance_km"] <= 10, "distance_km"
    ]

    median_valid_delivery = valid_delivery.median()
    median_valid_distance = valid_distance.median()

    df.loc[
        df["delivery_min"] > 90, "delivery_min"
    ] = median_valid_delivery

    df.loc[
        df["distance_km"] > 10, "distance_km"
    ] = median_valid_distance

    # 6. Remove blank delivery times
    df = df.dropna().copy()

    rows_clean = len(df)

    # 7. Derived columns
    df["order_date"] = pd.to_datetime(
        df["order_ts"]
    ).dt.normalize()

    df["order_hour"] = df["order_ts"].map(get_order_hour)

    df["band"] = df["order_hour"].map(get_band)

    df["on_time"] = (
        df["delivery_min"] <= 10
    ).astype(int)

    df["on_time_strict"] = (
        df["delivery_min"] < 10
    ).astype(int)

    df["fruits_veg"] = (
        df["category"] == "Fruits & Vegetables"
    ).astype(int)

    df["evening_peak"] = (
        df["band"] == "Evening"
    ).astype(int)

    # 8. Calculate final KPIs
    distinct_order_dates = count_distinct(df["order_date"])

    orders_mumbai = int(
        (df["city"].str.lower() == "mumbai").sum()
    )

    orders_bengaluru = int(
        (df["city"].str.lower() == "bengaluru").sum()
    )

    on_time_pct = df["on_time"].mean() * 100

    on_time_pct_strict = df["on_time_strict"].mean() * 100

    mean_delivery_min = df["delivery_min"].mean()

    median_delivery_min = df["delivery_min"].median()

    fruits_veg_orders = int(df["fruits_veg"].sum())

    evening_peak_orders = int(df["evening_peak"].sum())

    # 9. Store results in the exact required order
    results = [
        ("raw_rows", raw_rows),
        ("duplicate_rows", duplicate_rows),
        ("rows_after_dedupe", rows_after_dedupe),
        ("blank_delivery_min", blank_delivery_min),
        ("impossible_delivery", impossible_delivery),
        ("impossible_distance", impossible_distance),
        ("distinct_cluster_spellings_before", distinct_cluster_spellings_before),
        ("distinct_category_spellings_before", distinct_category_spellings_before),
        ("distinct_cluster_after", distinct_cluster_after),
        ("distinct_category_after", distinct_category_after),
        ("median_valid_delivery", median_valid_delivery),
        ("median_valid_distance", median_valid_distance),
        ("rows_clean", rows_clean),
        ("distinct_order_dates", distinct_order_dates),
        ("orders_mumbai", orders_mumbai),
        ("orders_bengaluru", orders_bengaluru),
        ("on_time_pct", on_time_pct),
        ("on_time_pct_strict", on_time_pct_strict),
        ("mean_delivery_min", mean_delivery_min),
        ("median_delivery_min", median_delivery_min),
        ("fruits_veg_orders", fruits_veg_orders),
        ("evening_peak_orders", evening_peak_orders)
    ]

    # 10. Save results
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(RESULT_PATH, "w", encoding="utf-8") as f:
        for key, value in results:
            f.write(f"{key} = {value}\n")

    # Save fingerprint
    fingerprint_path = os.path.join(
        OUTPUT_DIR, "fingerprint.txt"
    )

    with open(fingerprint_path, "w", encoding="utf-8") as f:
        f.write("\n".join(fingerprint_lines) + "\n")

    # Save cleaned dataset for later parts
    clean_path = os.path.join(
        OUTPUT_DIR, "orders_clean.csv"
    )

    df.to_csv(clean_path, index=False)

    # Print results
    print("\n".join(f"{key} = {value}" for key, value in results))

    print("\nFingerprint:")
    print("\n".join(fingerprint_lines))

    print("\nCleaned dataset saved:", clean_path)
    return df


if __name__ == "__main__":
    make_results()