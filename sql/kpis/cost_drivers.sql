/* ============================================================
   Cost Driver Analysis
   Healthcare Operations Analytics Platform
   ============================================================

   Objective:
   Identify operational drivers of cost by department,
   with a specific focus on the relationship between
   Length of Stay (LOS) and cost.

   This query supports executive decisions around:
   - Process optimization
   - Staffing and capacity planning
   - Cost containment initiatives
============================================================ */

SELECT
    department,

    -- Volume
    COUNT(*) AS total_visits,

    -- Length of Stay
    AVG(length_of_stay) AS avg_length_of_stay,
    PERCENTILE_CONT(0.5) 
        WITHIN GROUP (ORDER BY length_of_stay) AS median_length_of_stay,

    -- Cost
    AVG(cost) AS avg_cost_per_visit,
    SUM(cost) AS total_department_cost,

    -- Cost efficiency
    AVG(cost / NULLIF(length_of_stay, 0)) AS avg_cost_per_day

FROM patient_visits
GROUP BY department
ORDER BY avg_cost_per_visit DESC;
