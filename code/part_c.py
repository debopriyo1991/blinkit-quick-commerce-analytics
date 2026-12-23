import sys
sys.path.insert(0, ".")

import pandas as pd

from helpers import fmt, ols_report
from part_a import build_clean_data


def perform_regression_analysis(df):

    results = {}

    predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg",
        "riders_per_open_order"
    ]

    target = "delivery_min"

    # C.1.1 - Correlation analysis

    correlation_matrix = df[predictors].corr()

    results["corr_riders_evening_peak"] = (
        correlation_matrix.loc[
            "riders_per_open_order",
            "evening_peak"
        ]
    )

    results["corr_items_distance"] = (
        correlation_matrix.loc[
            "items",
            "distance_km"
        ]
    )

    # C.1.2 - Full regression model

    full_table, full_r2, full_n = ols_report(
        df[predictors],
        df[target]
    )

    results["full_model_r2"] = full_r2

    results["full_model_coef_evening_peak"] = (
        full_table.loc["evening_peak", "coef"]
    )

    results["full_model_coef_riders"] = (
        full_table.loc["riders_per_open_order", "coef"]
    )

    # C.1.3 - Final regression model

    final_predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg"
    ]

    final_table, final_r2, final_n = ols_report(
        df[final_predictors],
        df[target]
    )

    results["model_n"] = int(final_n)
    results["model_r2"] = final_r2

    terms = ["intercept"] + final_predictors

    for term in terms:

        results[f"coef_{term}"] = (
            final_table.loc[term, "coef"]
        )

        results[f"p_{term}"] = (
            final_table.loc[term, "p_value"]
        )

    return results, final_table


def rank_operational_fixes(df, results):

    # C.2.1 - Estimate minutes saved

    evening_peak_orders = int(
        df["evening_peak"].sum()
    )

    fruits_veg_orders = int(
        df["fruits_veg"].sum()
    )

    fixes = {
        "evening_peak_capacity": (
            results["coef_evening_peak"]
            * evening_peak_orders
        ),

        "fruits_veg_picking": (
            results["coef_fruits_veg"]
            * fruits_veg_orders
        ),

        "shorter_radius_0_5km": (
            results["coef_distance_km"]
            * 0.5
            * results["model_n"]
        )
    }

    # Rank fixes by estimated minutes saved

    ranked_fixes = sorted(
        fixes.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for rank, (fix, minutes_saved) in enumerate(
        ranked_fixes, start=1
    ):

        results[f"fix_rank_{rank}"] = fix

        results[f"fix_rank_{rank}_minutes_saved"] = (
            minutes_saved
        )

    return results


def perform_residual_analysis(df, results):

    # C.2.2 - Predict delivery time

    df = df.copy()

    def predict_delivery_time(row):

        return (
            results["coef_intercept"]
            + results["coef_items"] * row["items"]
            + results["coef_distance_km"] * row["distance_km"]
            + results["coef_evening_peak"] * row["evening_peak"]
            + results["coef_fruits_veg"] * row["fruits_veg"]
        )

    df["predicted_delivery_min"] = df.apply(
        predict_delivery_time,
        axis=1
    )

    # Calculate order-level residuals

    df["residual"] = (
        df["delivery_min"]
        - df["predicted_delivery_min"]
    )

    # Calculate mean residual by cluster

    residual_by_cluster = (
        df.groupby("cluster")["residual"]
        .mean()
        .to_frame()
        .sort_values(
            by="residual",
            ascending=False
        )
    )

    # Flag clusters above +0.5 minutes

    flagged_clusters = residual_by_cluster[
        residual_by_cluster["residual"] > 0.5
    ]

    flagged_cluster_names = sorted(
        flagged_clusters.index.tolist()
    )

    results["clusters_flagged_residual_gt_0_5"] = (
        "; ".join(flagged_cluster_names)
        if flagged_cluster_names
        else "none"
    )

    results["top_residual_cluster"] = (
        residual_by_cluster.index[0]
    )

    results["top_residual_cluster_mean"] = (
        residual_by_cluster.iloc[0]["residual"]
    )

    return results, residual_by_cluster


if __name__ == "__main__":

    df_clean, part_a_results = build_clean_data()

    # Execute C.1

    results, final_table = perform_regression_analysis(
        df_clean
    )

    # Execute C.2

    results = rank_operational_fixes(
        df_clean,
        results
    )

    results, residual_by_cluster = (
        perform_residual_analysis(
            df_clean,
            results
        )
    )

    # Save final regression table

    final_table.to_csv(
        "outputs/part_c_regression.csv",
        index_label="term",
        float_format="%.4f"
    )

    # Save cluster residual table

    residual_by_cluster.to_csv(
        "outputs/part_c_residual_by_cluster.csv",
        index_label="cluster",
        float_format="%.4f"
    )

    # Save combined C.1 and C.2 results

    with open("outputs/part_c_results.txt", "w") as f:

        for key, value in results.items():

            f.write(f"{key} = {fmt(value)}\n")

    print("Part C.1 completed successfully.")
    print("Part C.2 completed successfully.")
    print("Cleaned orders:", len(df_clean))
    print("Full model predictors: 5")
    print("Final model predictors: 4")
    print("Interventions ranked: 3")
    print("Clusters analysed:", len(residual_by_cluster))
    print(
        "Flagged clusters:",
        results["clusters_flagged_residual_gt_0_5"]
    )
    print("Total result keys:", len(results))
    print("All three output files generated.")
