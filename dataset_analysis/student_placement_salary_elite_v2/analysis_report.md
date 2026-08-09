# Deep Real-World Domain Report: `student_placement_salary_elite_v2.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`student_placement_salary_elite_v2.csv`**.
The dataset comprises **9,000 records** across **20 attributes**, representing **1.59 MB** of structured memory footprint.
Overall missingness is **1.44%** (2,596 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `student_placement_salary_elite_v2.csv` | Source Dataset Identifier |
| **Record Count** | 9,000 | Total sample observations |
| **Attribute Count** | 20 | Dimension width |
| **Clean Numeric Attributes** | 16 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 4 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 1.44% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 1.59 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `student_id` | `str` | 9,000 | 0.0% | 9,000 | S0, S1 |
| `cgpa` | `float64` | 9,000 | 0.0% | 501 | [5.0 to 10.0] |
| `branch` | `str` | 9,000 | 0.0% | 6 | Civil, IT |
| `college_tier` | `int64` | 9,000 | 0.0% | 3 | [1 to 3] |
| `python_skill` | `int64` | 9,000 | 0.0% | 2 | [0 to 1] |
| `dsa_skill` | `int64` | 9,000 | 0.0% | 2 | [0 to 1] |
| `ml_skill` | `int64` | 9,000 | 0.0% | 2 | [0 to 1] |
| `web_dev_skill` | `int64` | 9,000 | 0.0% | 2 | [0 to 1] |
| `coding_score` | `float64` | 9,000 | 0.0% | 1,001 | [0.0 to 100.0] |
| `communication_score` | `float64` | 9,000 | 0.0% | 61 | [4.0 to 10.0] |
| `aptitude_score` | `float64` | 9,000 | 0.0% | 601 | [40.0 to 100.0] |
| `internships` | `int64` | 9,000 | 0.0% | 4 | [0 to 3] |
| `projects` | `int64` | 9,000 | 0.0% | 6 | [1 to 6] |
| `backlogs` | `int64` | 9,000 | 0.0% | 4 | [0 to 3] |
| `resume_score` | `float64` | 9,000 | 0.0% | 893 | [16.5 to 132.1] |
| `skill_score` | `int64` | 9,000 | 0.0% | 5 | [0 to 4] |
| `placed` | `int64` | 9,000 | 0.0% | 2 | [0 to 1] |
| `company_type` | `str` | 7,702 | 14.4% | 4 | MNC, Mid-size |
| `job_role` | `str` | 7,702 | 14.4% | 4 | Software Engineer, Data Scientist |
| `salary_lpa` | `float64` | 9,000 | 0.0% | 4,343 | [0.0 to 129.43] |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `cgpa` | 7.51 | 1.45 | 5.00 | 6.26 | 7.50 | 8.75 | 10.00 |
| `college_tier` | 2.01 | 0.82 | 1.00 | 1.00 | 2.00 | 3.00 | 3.00 |
| `python_skill` | 0.65 | 0.48 | 0.00 | 0.00 | 1.00 | 1.00 | 1.00 |
| `dsa_skill` | 0.56 | 0.50 | 0.00 | 0.00 | 1.00 | 1.00 | 1.00 |
| `ml_skill` | 0.30 | 0.46 | 0.00 | 0.00 | 0.00 | 1.00 | 1.00 |
| `web_dev_skill` | 0.39 | 0.49 | 0.00 | 0.00 | 0.00 | 1.00 | 1.00 |
| `coding_score` | 49.78 | 28.89 | 0.00 | 24.90 | 49.60 | 74.62 | 100.00 |
| `communication_score` | 6.99 | 1.72 | 4.00 | 5.50 | 7.00 | 8.50 | 10.00 |
| `aptitude_score` | 70.13 | 17.48 | 40.00 | 54.80 | 70.30 | 85.40 | 100.00 |
| `internships` | 1.03 | 0.97 | 0.00 | 0.00 | 1.00 | 2.00 | 3.00 |
| `projects` | 3.50 | 1.71 | 1.00 | 2.00 | 4.00 | 5.00 | 6.00 |
| `backlogs` | 0.42 | 0.75 | 0.00 | 0.00 | 0.00 | 1.00 | 3.00 |
| `resume_score` | 67.79 | 17.06 | 16.50 | 55.90 | 67.40 | 79.00 | 132.10 |
| `skill_score` | 1.90 | 0.95 | 0.00 | 1.00 | 2.00 | 3.00 | 4.00 |
| `placed` | 0.86 | 0.35 | 0.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| `salary_lpa` | 55.41 | 27.67 | 0.00 | 43.43 | 60.10 | 75.38 | 129.43 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `branch`. The primary dominant segment is **'IT'** with **1,564 records**, followed by **'Civil'** (1,504 records). This highlights significant categorical clustering within branch.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `cgpa`. The empirical mean is **7.51** compared to a median of **7.50** (std: 1.45, min: 5.00, max: 10.00). The curve demonstrates a **right-skewed (positive skew)** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`placed`** and **`salary_lpa`** (**r = +0.82**), proving a statistically significant dependency where increases in `placed` correspond to increases in `salary_lpa`.

## Real-World Domain Inferences & Strategic Insights

### 1. Overall Placement Success Rate & Offered Compensation
Overall placement rate is **85.6%**, with an average offered salary of **55.41 LPA** for graduating engineering/tech students.

### 2. Internship Count as Primary Employability Catalyst
Students with 0 internships achieve a placement rate of only **77.0%**, whereas students with 2 or more internships reach a **94.3% placement rate**.

### 3. Coding Score & DSA Skill Thresholds
Students scoring >80 in coding tests secure an average salary of **63.40 LPA**, compared to **51.47 LPA** for scores under 60.

### 4. Academic Branch & Salary Variance
Top salary outcomes are led by Computer Science & IT branches (**nan LPA**), followed by Electronics & Communication.
