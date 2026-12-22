
import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt, welch_test
from part_a import build_clean_data


# ==========================================
# Part B.1 - Where the promise breaks
# ==========================================

def build_summary_table(df, group_column):

    grouped = df.groupby(group_column)

    summary = pd.DataFrame({
        "orders": grouped.size(),
        "on_time_pct": grouped["on_time"].mean() * 100,
        "mean_delivery_min": grouped["delivery_min"].mean()
    })

    summary = summary.sort_values(
        by="on_time_pct",
        ascending=True
    )

    return summary


def analyse_bottlenecks(df):

    df = df.copy()

    # Create combined Cluster and Band key
    df["cell"] = df["cluster"] + " | " + df["band"]

    # Generate four summary tables
    cell_table = build_summary_table(df, "cell")
    band_table = build_summary_table(df, "band")
    category_table = build_summary_table(df, "category")
    cluster_table = build_summary_table(df, "cluster")

    # Apply minimum order threshold
    cell_table = cell_table[cell_table["orders"] >= 150]

    # Identify three worst-performing cells
    bottleneck_cells = cell_table.index[:3].tolist()

    bottleneck_mask = df["cell"].isin(bottleneck_cells)

    # Capture mandatory B.1 result keys
    results = {}

    results["cells_with_150_or_more"] = len(cell_table)

    results["bottleneck_1"] = cell_table.index[0]
    results["bottleneck_1_on_time_pct"] = (
        cell_table.iloc[0]["on_time_pct"]
    )

    results["bottleneck_2"] = cell_table.index[1]
    results["bottleneck_2_on_time_pct"] = (
        cell_table.iloc[1]["on_time_pct"]
    )

    results["bottleneck_3"] = cell_table.index[2]
    results["bottleneck_3_on_time_pct"] = (
        cell_table.iloc[2]["on_time_pct"]
    )

    results["fourth_lowest_cell"] = cell_table.index[3]
    results["fourth_lowest_on_time_pct"] = (
        cell_table.iloc[3]["on_time_pct"]
    )

    results["lowest_band"] = band_table.index[0]
    results["lowest_band_on_time_pct"] = (
        band_table.iloc[0]["on_time_pct"]
    )

    results["lowest_category"] = category_table.index[0]
    results["lowest_category_on_time_pct"] = (
        category_table.iloc[0]["on_time_pct"]
    )

    results["lowest_cluster"] = cluster_table.index[0]
    results["lowest_cluster_on_time_pct"] = (
        cluster_table.iloc[0]["on_time_pct"]
    )

    results["bottleneck_orders"] = int(
        bottleneck_mask.sum()
    )

    return (
        df,
        results,
        cell_table,
        band_table,
        category_table,
        cluster_table
    )


# ==========================================
# Part B.2 - Are the patterns real?
# ==========================================

def perform_hypothesis_tests(df, cell_table, results):

    alpha = 0.05

    # --------------------------------------
    # Test 1 - Bottleneck versus the rest
    # --------------------------------------
    # H0: mean(a) >= mean(b)
    # H1: mean(a) < mean(b)

    bottleneck_cells = cell_table.index[:3].tolist()

    bottleneck_mask = df["cell"].isin(bottleneck_cells)

    # Group A: All non-bottleneck orders
    a = df.loc[
        ~bottleneck_mask,
        "delivery_min"
    ]

    # Group B: All three bottlenecks combined
    b = df.loc[
        bottleneck_mask,
        "delivery_min"
    ]

    # Perform Welch's one-tailed t-test
    mean_a, mean_b, t, dof, p_one_tail = welch_test(a, b)

    # Record Test 1 results
    results["test1_mean_a"] = mean_a
    results["test1_mean_b"] = mean_b
    results["test1_t"] = t
    results["test1_df"] = dof
    results["test1_p_one_tail"] = p_one_tail

    results["test1_reject_h0"] = (
        "yes" if p_one_tail < alpha else "no"
    )

    # --------------------------------------
    # Test 2 - Thane versus Powai
    # --------------------------------------
    # H0: mean(a) >= mean(b)
    # H1: mean(a) < mean(b)

    # Group A: All Thane orders
    a = df.loc[
        df["cluster"] == "Thane",
        "delivery_min"
    ]

    # Group B: All Powai orders
    b = df.loc[
        df["cluster"] == "Powai",
        "delivery_min"
    ]

    # Perform Welch's one-tailed t-test
    mean_a, mean_b, t, dof, p_one_tail = welch_test(a, b)

    # Record Test 2 results
    results["test2_mean_a"] = mean_a
    results["test2_mean_b"] = mean_b
    results["test2_t"] = t
    results["test2_df"] = dof
    results["test2_p_one_tail"] = p_one_tail

    results["test2_reject_h0"] = (
        "yes" if p_one_tail < alpha else "no"
    )

    return results


# ==========================================
# Execute Part B.1 and B.2
# ==========================================

if __name__ == "__main__":

    # Rebuild cleaned dataset using Part A
    df_clean, part_a_results = build_clean_data()

    # Execute Part B.1
    (
        df,
        results,
        cell_table,
        band_table,
        category_table,
        cluster_table
    ) = analyse_bottlenecks(df_clean)

    # Execute Part B.2
    results = perform_hypothesis_tests(
        df,
        cell_table,
        results
    )

    # Export Cluster x Band table
    cell_table.to_csv(
        "outputs/part_b_cell_table.csv",
        index_label="cell",
        float_format="%.4f"
    )

    # Export Band table
    band_table.to_csv(
        "outputs/part_b_band_table.csv",
        index_label="band",
        float_format="%.4f"
    )

    # Export Category table
    category_table.to_csv(
        "outputs/part_b_category_table.csv",
        index_label="category",
        float_format="%.4f"
    )

    # Export Cluster table
    cluster_table.to_csv(
        "outputs/part_b_cluster_table.csv",
        index_label="cluster",
        float_format="%.4f"
    )

    # Export all 28 mandatory result keys
    with open("outputs/part_b_results.txt", "w") as f:

        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("Part B.1 completed successfully.")
    print("Part B.2 completed successfully.")
    print("Cleaned orders:", len(df))
    print("Eligible cells:", len(cell_table))
    print("Bottleneck orders:", results["bottleneck_orders"])
    print("Test 1 - Reject H0:", results["test1_reject_h0"])
    print("Test 2 - Reject H0:", results["test2_reject_h0"])
    print("Total result keys:", len(results))
    print("All five output files generated.")
