/* ============================================================
   Patient Throughput Analysis
   Healthcare Operations Analytics Platform
   ============================================================

   Objective:
   Measure how efficiently patients are processed
   across departments over time.

   Throughput is defined as:
   - Number of patient visits per active day

   This metric supports decisions related to:
   - Capacity planning
   - Staffing and scheduling
   - Bottleneck identification
============================================================ */

SELECT
    department,

    -- Volume
    COUNT(*) AS total_visits,

    -- Time coverage
    COUNT(DISTINCT DATE(admit_date)) AS active_days,

    -- Core throughput metric
    COUNT(*) / NULLIF(COUNT(DISTINCT DATE(admit_date)), 0)
        AS avg_daily_throughput,

    -- Optional distribution context
    MIN(DATE(admit_date)) AS first_admit_date,
    MAX(DATE(admit_date)) AS last_admit_date

FROM patient_visits
GROUP BY department
ORDER BY avg_daily_throughput DESC;
