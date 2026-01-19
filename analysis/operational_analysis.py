"""
Operational Analysis
====================

Purpose
-------
Translate cleaned healthcare visit data into
decision-ready operational KPIs for leadership.

This module mirrors how healthcare advisory firms
analyze operational performance:
- patient flow
- resource utilization
- cost efficiency
- departmental bottlenecks

Design Principles
-----------------
- KPI-first (metrics leadership cares about)
- Department-level aggregation
- Clear, interpretable outputs
- No model overengineering
"""

from __future__ import annotations
import pandas as pd


# ------------------------------------------------------------
# Core KPI Computations
# ------------------------------------------------------------

def department_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute core operational KPIs by department.

    KPIs:
    - Average Length of Stay (LOS)
    - Median Length of Stay
    - Average Cost per Visit
    - Total Visits

    Parameters
    ----------
    df : pd.DataFrame
        Expected columns:
        - department
        - length_of_stay
        - cost

    Returns
    -------
    pd.DataFrame
        One row per department with key KPIs.
    """

    kpis = (
        df.groupby("department")
        .agg(
            total_visits=("patient_id", "count"),
            avg_length_of_stay=("length_of_stay", "mean"),
            median_length_of_stay=("length_of_stay", "median"),
            avg_cost_per_visit=("cost", "mean"),
        )
        .reset_index()
    )

    return kpis.round(2)


# ------------------------------------------------------------
# Throughput Analysis
# ------------------------------------------------------------

def throughput_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Measure patient throughput by department.

    Throughput is approximated as:
    - Average number of patient visits per day

    This helps identify bottlenecks and capacity constraints.
    """

    df = df.copy()
    df["admit_date"] = pd.to_datetime(df["admit_date"])

    throughput = (
        df.groupby("department")
        .agg(
            total_visits=("patient_id", "count"),
            active_days=("admit_date", lambda x: x.nunique()),
        )
        .reset_index()
    )

    throughput["avg_daily_throughput"] = (
        throughput["total_visits"] / throughput["active_days"]
    )

    return throughput.round(2)


# ------------------------------------------------------------
# Provider Utilization
# ------------------------------------------------------------

def provider_utilization(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze provider workload distribution.

    Metrics:
    - Patients seen per provider
    - Average LOS per provider

    Useful for identifying workload imbalance.
    """

    utilization = (
        df.groupby("provider_id")
        .agg(
            patients_seen=("patient_id", "count"),
            avg_length_of_stay=("length_of_stay", "mean"),
        )
        .reset_index()
        .sort_values("patients_seen", ascending=False)
    )

    return utilization.round(2)


# ------------------------------------------------------------
# Cost Drivers
# ------------------------------------------------------------

def cost_driver_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Identify cost drivers by department.

    Used to support cost optimization discussions.
    """

    cost_drivers = (
        df.groupby("department")
        .agg(
            avg_cost=("cost", "mean"),
            avg_length_of_stay=("length_of_stay", "mean"),
        )
        .reset_index()
    )

    return cost_drivers.round(2)


# ------------------------------------------------------------
# Executive Summary Helper
# ------------------------------------------------------------

def generate_insights(df: pd.DataFrame) -> list[str]:
    """
    Generate qualitative insights for executive reporting.

    Returns plain-English statements that can be
    directly used in executive summaries.
    """

    insights = []

    dept_kpis = department_kpis(df)
    max_los_dept = dept_kpis.loc[
        dept_kpis["avg_length_of_stay"].idxmax(), "department"
    ]

    insights.append(
        f"Department with highest average length of stay: {max_los_dept}."
    )

    cost_df = cost_driver_analysis(df)
    max_cost_dept = cost_df.loc[
        cost_df["avg_cost"].idxmax(), "department"
    ]

    insights.append(
        f"Department with highest average cost per visit: {max_cost_dept}."
    )

    insights.append(
        "Variation in length of stay suggests opportunities for targeted "
        "process improvement and resource optimization."
    )

    return insights


# ------------------------------------------------------------
# Script Usage (Consulting Workflow)
# ------------------------------------------------------------

if __name__ == "__main__":
    df = pd.read_csv("data/processed/patient_visits.csv")

    print("\n=== Department KPIs ===")
    print(department_kpis(df))

    print("\n=== Throughput ===")
    print(throughput_analysis(df))

    print("\n=== Provider Utilization ===")
    print(provider_utilization(df).head())

    print("\n=== Cost Drivers ===")
    print(cost_driver_analysis(df))

    print("\n=== Executive Insights ===")
    for insight in generate_insights(df):
        print("-", insight)
