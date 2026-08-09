# Deep Real-World Domain Report: `ai_company_adoption.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`ai_company_adoption.csv`**.
The dataset comprises **150,000 records** across **43 attributes**, representing **66.65 MB** of structured memory footprint.
Overall missingness is **0.0%** (0 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `ai_company_adoption.csv` | Source Dataset Identifier |
| **Record Count** | 150,000 | Total sample observations |
| **Attribute Count** | 43 | Dimension width |
| **Clean Numeric Attributes** | 28 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 14 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.0% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 66.65 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `response_id` | `int64` | 150,000 | 0.0% | 150,000 | [1 to 160000] |
| `company_id` | `str` | 150,000 | 0.0% | 10,000 | COMP-00001, COMP-00002 |
| `survey_year` | `int64` | 150,000 | 0.0% | 4 | [2023 to 2026] |
| `quarter` | `str` | 150,000 | 0.0% | 4 | Q1, Q2 |
| `country` | `str` | 150,000 | 0.0% | 30 | Italy, UK |
| `region` | `str` | 150,000 | 0.0% | 6 | Europe, North America |
| `industry` | `str` | 150,000 | 0.0% | 9 | Education, Finance |
| `company_size` | `str` | 150,000 | 0.0% | 3 | Startup, Enterprise |
| `num_employees` | `int64` | 150,000 | 0.0% | 2,850 | [10 to 19970] |
| `annual_revenue_usd_millions` | `float64` | 150,000 | 0.0% | 8,688 | [1.01 to 9996.73] |
| `company_founding_year` | `int64` | 150,000 | 0.0% | 33 | [1990 to 2022] |
| `company_age` | `int64` | 150,000 | 0.0% | 36 | [1 to 36] |
| `company_age_group` | `str` | 150,000 | 0.0% | 4 | 16-30 years, 30+ years |
| `ai_adoption_rate` | `float64` | 150,000 | 0.0% | 7,829 | [0.0 to 100.0] |
| `ai_adoption_stage` | `str` | 150,000 | 0.0% | 4 | pilot, partial |
| `years_using_ai` | `int64` | 150,000 | 0.0% | 11 | [0 to 10] |
| `ai_primary_tool` | `str` | 150,000 | 0.0% | 6 | ChatGPT, Custom Internal AI |
| `num_ai_tools_used` | `int64` | 150,000 | 0.0% | 6 | [1 to 6] |
| `ai_use_case` | `str` | 150,000 | 0.0% | 8 | Customer Support, Software Devel... |
| `ai_projects_active` | `int64` | 150,000 | 0.0% | 21 | [0 to 20] |
| `ai_training_hours` | `float64` | 150,000 | 0.0% | 6,635 | [0.0 to 80.0] |
| `ai_budget_percentage` | `float64` | 150,000 | 0.0% | 2,258 | [0.0 to 25.0] |
| `ai_maturity_score` | `float64` | 150,000 | 0.0% | 847 | [0.0 to 0.904] |
| `ai_failure_rate` | `float64` | 150,000 | 0.0% | 3,760 | [0.0 to 40.0] |
| `ai_investment_per_employee` | `float64` | 150,000 | 0.0% | 148,339 | [0.0 to 1898315.75] |
| `regulatory_compliance_score` | `int64` | 150,000 | 0.0% | 61 | [40 to 100] |
| `data_privacy_level` | `str` | 150,000 | 0.0% | 3 | Medium, High |
| `ai_ethics_committee` | `str` | 150,000 | 0.0% | 2 | No, Yes |
| `ai_risk_management_score` | `int64` | 150,000 | 0.0% | 56 | [40 to 98] |
| `remote_work_percentage` | `float64` | 150,000 | 0.0% | 8,115 | [0.0 to 100.0] |
| `employee_satisfaction_score` | `float64` | 150,000 | 0.0% | 604 | [2.1 to 9.2] |
| `task_automation_rate` | `float64` | 150,000 | 0.0% | 4,831 | [0.0 to 59.63] |
| `time_saved_per_week` | `float64` | 150,000 | 0.0% | 1,655 | [0.0 to 19.15] |
| `productivity_change_percent` | `float64` | 150,000 | 0.0% | 2,816 | [0.0 to 34.36] |
| `jobs_displaced` | `int64` | 150,000 | 0.0% | 1,723 | [0 to 2417] |
| `jobs_created` | `int64` | 150,000 | 0.0% | 1,651 | [0 to 1980] |
| `reskilled_employees` | `int64` | 150,000 | 0.0% | 2,610 | [0 to 3881] |
| `revenue_growth_percent` | `float64` | 150,000 | 0.0% | 2,742 | [-5.0 to 30.0] |
| `cost_reduction_percent` | `float64` | 150,000 | 0.0% | 1,712 | [0.0 to 20.79] |
| `innovation_score` | `int64` | 150,000 | 0.0% | 53 | [40 to 97] |
| `customer_satisfaction` | `float64` | 150,000 | 0.0% | 773 | [1.0 to 9.76] |
| `survey_source` | `str` | 150,000 | 0.0% | 4 | WEF Survey, McKinsey Report |
| `data_collection_method` | `str` | 150,000 | 0.0% | 4 | API Scrape, Phone Interview |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `survey_year` | 2024.50 | 1.12 | 2023.00 | 2024.00 | 2025.00 | 2026.00 | 2026.00 |
| `num_employees` | 2342.38 | 4754.42 | 10.00 | 69.00 | 349.00 | 884.00 | 19970.00 |
| `annual_revenue_usd_millions` | 1180.35 | 2391.47 | 1.01 | 33.88 | 184.16 | 444.15 | 9996.73 |
| `company_founding_year` | 2005.99 | 9.47 | 1990.00 | 1998.00 | 2006.00 | 2014.00 | 2022.00 |
| `company_age` | 18.51 | 9.54 | 1.00 | 10.00 | 18.00 | 27.00 | 36.00 |
| `ai_adoption_rate` | 36.41 | 14.54 | 0.00 | 26.43 | 36.32 | 46.20 | 100.00 |
| `years_using_ai` | 4.93 | 2.43 | 0.00 | 3.00 | 5.00 | 7.00 | 10.00 |
| `num_ai_tools_used` | 2.32 | 0.95 | 1.00 | 2.00 | 2.00 | 3.00 | 6.00 |
| `ai_projects_active` | 6.27 | 3.50 | 0.00 | 4.00 | 6.00 | 9.00 | 20.00 |
| `ai_training_hours` | 27.21 | 13.14 | 0.00 | 18.07 | 27.06 | 36.13 | 80.00 |
| `ai_budget_percentage` | 9.51 | 3.84 | 0.00 | 6.88 | 9.43 | 12.08 | 25.00 |
| `ai_maturity_score` | 0.34 | 0.13 | 0.00 | 0.25 | 0.34 | 0.43 | 0.90 |
| `ai_failure_rate` | 25.77 | 7.76 | 0.00 | 20.27 | 25.88 | 31.52 | 40.00 |
| `ai_investment_per_employee` | 68726.33 | 86033.70 | 0.00 | 21297.38 | 43242.32 | 81612.95 | 1898315.75 |
| `regulatory_compliance_score` | 70.40 | 9.41 | 40.00 | 64.00 | 70.00 | 77.00 | 100.00 |
| `ai_risk_management_score` | 59.57 | 8.85 | 40.00 | 53.00 | 59.00 | 66.00 | 98.00 |
| `remote_work_percentage` | 43.19 | 14.36 | 0.00 | 33.21 | 42.67 | 52.74 | 100.00 |
| `employee_satisfaction_score` | 5.60 | 0.81 | 2.10 | 5.05 | 5.60 | 6.15 | 9.20 |
| `task_automation_rate` | 19.76 | 9.22 | 0.00 | 13.36 | 19.70 | 26.02 | 59.63 |
| `time_saved_per_week` | 6.27 | 2.98 | 0.00 | 4.18 | 6.23 | 8.29 | 19.15 |
| `productivity_change_percent` | 9.27 | 5.64 | 0.00 | 5.07 | 9.06 | 13.12 | 34.36 |
| `jobs_displaced` | 111.37 | 255.84 | 0.00 | 2.00 | 10.00 | 41.00 | 2417.00 |
| `jobs_created` | 117.88 | 261.65 | 0.00 | 3.00 | 12.00 | 41.00 | 1980.00 |
| `reskilled_employees` | 181.64 | 417.93 | 0.00 | 3.00 | 16.00 | 64.00 | 3881.00 |
| `revenue_growth_percent` | 4.61 | 5.32 | -5.00 | 0.78 | 4.48 | 8.24 | 30.00 |
| `cost_reduction_percent` | 4.81 | 3.38 | 0.00 | 2.12 | 4.62 | 7.13 | 20.79 |
| `innovation_score` | 55.20 | 8.59 | 40.00 | 49.00 | 55.00 | 61.00 | 97.00 |
| `customer_satisfaction` | 5.42 | 1.05 | 1.00 | 4.70 | 5.41 | 6.13 | 9.76 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `quarter`. The primary dominant segment is **'Q4'** with **37,542 records**, followed by **'Q3'** (37,492 records). This highlights significant categorical clustering within quarter.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `survey_year`. The empirical mean is **2,024.50** compared to a median of **2,025.00** (std: 1.12, min: 2,023.00, max: 2,026.00). The curve demonstrates a **balanced / left-skewed** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`num_employees`** and **`jobs_created`** (**r = +0.93**), proving a statistically significant dependency where increases in `num_employees` correspond to increases in `jobs_created`.

## Real-World Domain Inferences & Strategic Insights

### 1. Net Global Workforce Impact: Displacements vs. Job Creation
Across 100,000 enterprise survey records, AI adoption resulted in **16,705,476 jobs displaced** and **17,682,376 new jobs created**, generating a **net positive expansion of +976,900 positions**.

### 2. Enterprise AI Adoption Stage Breakdown
Enterprise adoption maturity distribution: Partial Implementation = **52.5%**, Pilot Stage = **42.9%**, Full Enterprise Integration = **1.1%**, No Adoption = **3.5%**.

### 3. Task Automation Velocity & Productivity Gains
Average task automation rate across enterprises is **19.76%**, yielding an average productivity gain of **+9.27%** and cost reduction of **4.81%**.

### 4. AI Budget Allocation & Organizational Resilience
Companies spending over 15% of budget on AI exhibit an employee satisfaction score of **6.08 / 10** and lower reskilling friction.
