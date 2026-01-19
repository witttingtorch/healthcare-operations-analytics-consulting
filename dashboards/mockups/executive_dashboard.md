# Executive Operations Dashboard
Healthcare Operations Analytics Platform

---

## 🎯 Dashboard Objective

Provide leadership with a **single, consolidated view** of healthcare
operational performance to support decisions on:

- Patient flow
- Resource allocation
- Cost control
- Process improvement priorities

This dashboard is designed for **monthly and quarterly executive reviews**.

---

## 🧭 Dashboard Layout (Power BI / Tableau Style)

### Section 1: Executive KPI Scorecards (Top Row)

Displayed as large KPI tiles:

| KPI | Description |
|----|------------|
| Average Length of Stay (LOS) | Mean days per patient visit |
| Average Daily Throughput | Patients processed per day |
| Average Cost per Visit | Cost efficiency indicator |
| Total Visits | Overall demand volume |

These KPIs answer:
> “How are we performing overall?”

---

### Section 2: Department Performance Comparison

**Visuals**
- Bar chart: Average LOS by Department
- Bar chart: Average Cost per Visit by Department

**Purpose**
- Identify departments with operational inefficiencies
- Highlight cost and time drivers

**Executive Question Answered**
> “Where should we focus improvement efforts?”

---

### Section 3: Patient Throughput Trends

**Visuals**
- Line chart: Daily / weekly patient throughput
- Trend comparison across departments

**Purpose**
- Detect capacity constraints
- Identify seasonal or operational spikes

**Executive Question Answered**
> “Are we handling patient demand effectively?”

---

### Section 4: Provider Utilization

**Visuals**
- Ranked bar chart: Patients seen per provider
- Scatter plot: Patients seen vs average LOS

**Purpose**
- Identify workload imbalance
- Support staffing and scheduling decisions

**Executive Question Answered**
> “Are our providers evenly utilized?”

---

### Section 5: Cost Drivers & Efficiency

**Visuals**
- Scatter plot: Average LOS vs Average Cost
- Highlight high-cost / long-stay departments

**Purpose**
- Understand cost drivers
- Support process redesign discussions

**Executive Question Answered**
> “What operational factors are driving cost?”

---

## 📊 Key Filters (Global)

- Date range
- Department
- Provider

Filters allow leadership to:
- Drill into specific problem areas
- Compare performance across time and units

---

## 📈 Data Sources

- Patient visit records
- Departmental assignments
- Provider workload data

Metrics are powered by:
- SQL-defined KPIs (`sql/kpis/`)
- ETL pipelines (`etl/`)
- Validated analytics outputs (`analysis/`)

---

## 🧠 Executive Interpretation Guidance

**Recommended usage:**
1. Review top KPI tiles for overall performance
2. Identify outlier departments (LOS or cost)
3. Investigate throughput and utilization patterns
4. Prioritize improvement initiatives accordingly

---

## ⚠️ Notes & Assumptions

- All data shown is synthetically generated
- Length of stay and cost metrics are averaged
- Dashboard is intended for **strategic review**, not real-time monitoring

---

## 📌 Outcome

This dashboard enables leadership to:
- Identify bottlenecks
- Optimize resource allocation
- Improve patient flow
- Reduce unnecessary cost

It is designed to support **evidence-based operational decision-making**.
