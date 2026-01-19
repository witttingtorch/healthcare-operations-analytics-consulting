/* ============================================================
   Provider Utilization Analysis
   Healthcare Operations Analytics Platform
   ============================================================

   Objective:
   Assess provider workload distribution and identify
   utilization imbalances that may impact efficiency,
   quality of care, and provider burnout.

   This analysis supports decisions related to:
   - Staffing levels
   - Scheduling optimization
   - Resource allocation
============================================================ */

SELECT
    provider_id,

    -- Volume
    COUNT(*) AS patients_seen,

    -- Time intensity
    AVG(length_of_stay) AS avg_length_of_stay,
    PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY length_of_stay) AS median_length_of_stay,

    -- Workload period
    COUNT(DISTINCT DATE(admit_date)) AS active_days,

    -- Utilization proxy
    COUNT(*) / NULLIF(COUNT(DISTINCT DATE(admit_date)), 0)
        AS avg_patients_per_day

FROM patient_visits
GROUP BY provider_id
ORDER BY avg_patients_per_day DESC;
