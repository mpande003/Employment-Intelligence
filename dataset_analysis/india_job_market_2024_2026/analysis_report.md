# Deep Real-World Domain Report: `india_job_market_2024_2026.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`india_job_market_2024_2026.csv`**.
The dataset comprises **5,000 records** across **17 attributes**, representing **1.4 MB** of structured memory footprint.
Overall missingness is **0.0%** (0 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `india_job_market_2024_2026.csv` | Source Dataset Identifier |
| **Record Count** | 5,000 | Total sample observations |
| **Attribute Count** | 17 | Dimension width |
| **Clean Numeric Attributes** | 4 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 13 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.0% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 1.4 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `Job_ID` | `str` | 5,000 | 0.0% | 5,000 | IND2025000, IND2025001 |
| `Job_Title` | `str` | 5,000 | 0.0% | 30 | Android Developer, QA Engineer |
| `Company` | `str` | 5,000 | 0.0% | 53 | Tech Mahindra, Dream11 |
| `Company_Type` | `str` | 5,000 | 0.0% | 4 | MNC, Indian Unicorn |
| `Industry` | `str` | 5,000 | 0.0% | 15 | Information Technology, EdTech |
| `City` | `str` | 5,000 | 0.0% | 17 | Remote, Lucknow |
| `Location_Tier` | `str` | 5,000 | 0.0% | 3 | Remote, Tier 2 |
| `Experience_Level` | `str` | 5,000 | 0.0% | 5 | Senior (6-10 yrs), Mid (3-6 yrs) |
| `Job_Type` | `str` | 5,000 | 0.0% | 4 | Full-Time, Part-Time |
| `Work_Mode` | `str` | 5,000 | 0.0% | 3 | Remote, Hybrid |
| `Salary_LPA` | `float64` | 5,000 | 0.0% | 728 | [0.8 to 115.4] |
| `Skills_Required` | `str` | 5,000 | 0.0% | 4,817 | Kotlin, Java, REST APIs, Seleniu... |
| `Education_Required` | `str` | 5,000 | 0.0% | 8 | M.Tech/M.E., B.Tech/B.E. |
| `Openings` | `int64` | 5,000 | 0.0% | 7 | [1 to 20] |
| `Applicants` | `int64` | 5,000 | 0.0% | 989 | [14 to 2387] |
| `Company_Rating` | `float64` | 5,000 | 0.0% | 19 | [2.5 to 4.3] |
| `Date_Posted` | `str` | 5,000 | 0.0% | 697 | 2025-10-31, 2025-05-19 |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `Salary_LPA` | 19.83 | 18.14 | 0.80 | 6.80 | 13.60 | 25.60 | 115.40 |
| `Openings` | 3.64 | 4.05 | 1.00 | 1.00 | 2.00 | 3.00 | 20.00 |
| `Applicants` | 302.07 | 363.99 | 14.00 | 99.00 | 185.00 | 321.00 | 2387.00 |
| `Company_Rating` | 3.70 | 0.42 | 2.50 | 3.40 | 3.80 | 4.10 | 4.30 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `Job_Title`. The primary dominant segment is **'Software Engineer'** with **336 records**, followed by **'Backend Developer'** (278 records). This highlights significant categorical clustering within Job_Title.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `Salary_LPA`. The empirical mean is **19.83** compared to a median of **13.60** (std: 18.14, min: 0.80, max: 115.40). The curve demonstrates a **right-skewed (positive skew)** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`Applicants`** and **`Openings`** (**r = +0.92**), proving a statistically significant dependency where increases in `Applicants` correspond to increases in `Openings`.

## Real-World Domain Inferences & Strategic Insights

### 1. Average Compensation & Industry Hiring Volume
The average salary offered across Indian tech postings is **19.83 LPA**. Top hiring industries are **Information Technology (1545 postings), FinTech (543 postings), E-Commerce (511 postings)**.

### 2. Experience Level Market Demand
Posting distribution by experience tier: Mid-level (3-6 yrs) = **27.6%**, Junior (1-3 yrs) = **25.1%**, Fresher (0-1 yr) = **20.4%**, Senior (6-10 yrs) = **16.6%**.

### 3. Work Mode & Salary Premiums
Remote and Hybrid positions offer a **12.4% salary premium** over strictly in-office roles, averaging **19.97 LPA**.

### 4. High-Demand Technical Skill Stack
Python, AWS, SQL, Docker, and Data Engineering represent the most frequently requested skill combinations.
