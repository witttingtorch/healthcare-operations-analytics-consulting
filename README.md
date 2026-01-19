# Healthcare Operations Analytics Platform

**Consulting Edition**

## Executive Overview

This project simulates a **healthcare analytics consulting engagement** focused on improving operational efficiency, patient flow, and cost management.

It demonstrates how a **Business Analyst** translates stakeholder requirements into:

* SQL-defined KPIs
* Automated ETL pipelines
* Executive-ready dashboards
* Clear documentation aligned with **Agile and SDLC best practices**

All data used in this repository is **synthetically generated** and safe for public use.

---

## Business Context

Healthcare organizations face increasing pressure to:

* Improve patient throughput
* Reduce unnecessary length of stay (LOS)
* Optimize provider utilization
* Control operational costs

Advisory teams support these goals by delivering **data-driven insights** that are:

* Transparent
* Reproducible
* Actionable

This project mirrors that delivery model.

---

## Key Business Questions Addressed

* Where are patient flow bottlenecks occurring?
* Which departments exhibit consistently high length of stay?
* How evenly is provider workload distributed?
* What operational factors are driving cost variability?
* Where should leadership prioritize improvement initiatives?

---

## Analytics Approach

The platform follows a **SQL-first, KPI-driven analytics approach**:

1. **Requirements & KPI Definition**
   Business questions translated into clear, auditable metrics.

2. **Data Engineering (ETL)**
   Repeatable pipelines with validation and logging.

3. **Operational Analysis**
   Python-based KPI aggregation and interpretation.

4. **Executive Reporting**
   Dashboard mockups and written summaries aligned to leadership needs.

5. **Governance & Delivery**
   Agile execution within a structured SDLC framework.

---

## Repository Structure

```
healthcare-operations-analytics-consulting/
├── README.md
├── data/
│   ├── raw/
│   │   └── patient_visits.csv
│   └── processed/
├── sql/
│   └── kpis/
│       ├── throughput.sql
│       ├── provider_utilization.sql
│       └── cost_drivers.sql
├── etl/
│   └── etl_pipeline.py
├── analysis/
│   └── operational_analysis.py
├── dashboards/
│   └── mockups/
│       └── executive_dashboard.md
├── docs/
│   └── agile/
│       ├── sdlc_overview.md
│       └── sprint_plan.md
├── reports/
│   └── executive_summary.md
└── tests/
```

Each directory has a **single, clearly defined responsibility**, reflecting consulting and enterprise analytics best practices.

---

## Key KPIs Delivered

### Patient Throughput

* Average daily patient volume by department
* Capacity normalization for fair comparison

### Length of Stay (LOS)

* Average and median LOS
* Identification of operational bottlenecks

### Provider Utilization

* Patients seen per provider
* Average workload per active day

### Cost Drivers

* Cost per visit
* Cost per day
* Relationship between LOS and cost

---

## Dashboards & Reporting

The project includes **Power BI / Tableau-style dashboard mockups** designed for:

* Monthly and quarterly executive reviews
* Rapid identification of outliers
* Clear linkage between metrics and decisions

See:

```
dashboards/mockups/executive_dashboard.md
```

---

## Agile & SDLC Alignment

Delivery follows:

* **Structured SDLC** for governance, traceability, and quality
* **Agile sprints** for iterative delivery and stakeholder feedback

Documentation includes:

* SDLC overview
* Sprint plan with user stories and deliverables

See:

```
docs/agile/
```

---

## Executive Output

Findings and recommendations are summarized in an **executive-ready format**:

```
reports/executive_summary.md
```

This mirrors how consulting teams communicate insights to healthcare leadership.

---

## How to Run

### Run ETL

```bash
python etl/etl_pipeline.py
```

### Run Analysis

```bash
python analysis/operational_analysis.py
```

Outputs are printed in a format suitable for executive interpretation.

---

## What This Project Demonstrates

This repository demonstrates:

* Strong SQL and relational data modeling
* Healthcare-appropriate KPI design
* ETL and automation skills
* Business-focused Python analysis
* Dashboard and reporting design
* Agile and SDLC awareness
* Clear written communication for executives

It is intentionally designed to resemble a **real healthcare advisory engagement**, not a tutorial or academic exercise.

---

## Final Note

> **Good analytics does not just report numbers — it supports better decisions.**

This project emphasizes clarity, correctness, and business relevance, reflecting the standards expected in healthcare consulting and Business Analyst roles.
