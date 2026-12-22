import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


# Standardise cluster names
def standardise_cluster(value):
    cluster_map = {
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

    return cluster_map[value.strip().lower()]


# Standardise category names
def standardise_category(value):
    return value.strip().lower().replace(" and ", " & ").title()


# Extract hour from order timestamp
def extract_hour(ts):
    return int(ts[11:13])


# Classify orders into time bands
def get_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 14:
        return "Lunch"
    elif 15 <= hour <= 18:
        return "Afternoon"
    elif 19 <= hour <= 22:
        return "Evening"


# Reusable data cleaning function
def build_clean_data():

    # Load raw dataset
    df = load_csv("data/orders_raw.csv")
    results = {}

    results["raw_rows"] = len(df)

    # Rule 1: Remove exact duplicates
    results["duplicate_rows"] = int(df.duplicated().sum())

    df = drop_exact_duplicates(df).copy()

    results["rows_after_dedupe"] = len(df)

    # Rule 2: Count defects before correction
    results["blank_delivery_min"] = int(
        df["delivery_min"].isna().sum()
    )

    results["impossible_delivery"] = int(
        (df["delivery_min"] > 90).sum()
    )

    results["impossible_distance"] = int(
        (df["distance_km"] > 10).sum()
    )

    results["distinct_cluster_spellings_before"] = count_distinct(
        df["cluster"]
    )

    results["distinct_category_spellings_before"] = count_distinct(
        df["category"]
    )

    # Rule 3: Standardise text
    df["cluster"] = df["cluster"].map(standardise_cluster)

    df["category"] = df["category"].map(standardise_category)

    results["distinct_cluster_after"] = count_distinct(
        df["cluster"]
    )

    results["distinct_category_after"] = count_distinct(
        df["category"]
    )

    # Validate standardisation
    assert results["distinct_cluster_after"] == 6
    assert results["distinct_category_after"] == 5

    # Rule 4: Calculate valid medians before replacement
    median_delivery = df.loc[
        df["delivery_min"] <= 90, "delivery_min"
    ].median()

    median_distance = df.loc[
        df["distance_km"] <= 10, "distance_km"
    ].median()

    results["median_valid_delivery"] = median_delivery
    results["median_valid_distance"] = median_distance

    # Replace impossible values
    df.loc[
        df["delivery_min"] > 90, "delivery_min"
    ] = median_delivery

    df.loc[
        df["distance_km"] > 10, "distance_km"
    ] = median_distance

    # Rule 5: Remove blank delivery times
    df = df.dropna(subset=["delivery_min"]).copy()

    results["rows_clean"] = len(df)

    # Rule 6: Create derived columns
    df["order_date"] = pd.to_datetime(
        df["order_ts"]
    ).dt.normalize()

    df["order_hour"] = df["order_ts"].map(extract_hour)

    df["band"] = df["order_hour"].map(get_band)

    df["on_time"] = (df["delivery_min"] <= 10).astype(int)

    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)

    df["fruits_veg"] = (
        df["category"] == "Fruits & Vegetables"
    ).astype(int)

    df["evening_peak"] = (
        df["band"] == "Evening"
    ).astype(int)

    # Calculate required KPIs
    results["distinct_order_dates"] = count_distinct(
        df["order_date"]
    )

    results["orders_mumbai"] = int(
        (df["city"] == "Mumbai").sum()
    )

    results["orders_bengaluru"] = int(
        (df["city"] == "Bengaluru").sum()
    )

    results["on_time_pct"] = df["on_time"].mean() * 100

    results["on_time_pct_strict"] = (
        df["on_time_strict"].mean() * 100
    )

    results["mean_delivery_min"] = df["delivery_min"].mean()

    results["median_delivery_min"] = df["delivery_min"].median()

    results["fruits_veg_orders"] = int(df["fruits_veg"].sum())

    results["evening_peak_orders"] = int(df["evening_peak"].sum())

    return df, results


# Execute only when this script is run directly
if __name__ == "__main__":

    df_clean, results = build_clean_data()

    # Write required results
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("Part A.1 completed successfully.")
    print("Cleaned rows:", len(df_clean))
    print("Results saved to outputs/part_a_results.txt")
