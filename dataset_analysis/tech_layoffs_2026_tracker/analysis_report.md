# Deep Real-World Domain Report: `tech_layoffs_2026_tracker.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`tech_layoffs_2026_tracker.csv`**.
The dataset comprises **28 records** across **26 attributes**, representing **0.01 MB** of structured memory footprint.
Overall missingness is **0.0%** (0 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `tech_layoffs_2026_tracker.csv` | Source Dataset Identifier |
| **Record Count** | 28 | Total sample observations |
| **Attribute Count** | 26 | Dimension width |
| **Clean Numeric Attributes** | 9 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 16 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.0% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 0.01 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `company` | `str` | 28 | 0.0% | 27 | Amazon, Block |
| `layoff_date` | `str` | 28 | 0.0% | 23 | 2026-01-15, 2026-02-28 |
| `jobs_cut` | `int64` | 28 | 0.0% | 18 | [50 to 30000] |
| `pct_workforce_cut` | `float64` | 28 | 0.0% | 18 | [0.1 to 40.0] |
| `sector` | `str` | 28 | 0.0% | 23 | E-Commerce/Cloud, Fintech |
| `country` | `str` | 28 | 0.0% | 10 | USA, Australia |
| `hq_city` | `str` | 28 | 0.0% | 20 | Seattle, San Francisco |
| `ai_cited` | `bool` | 28 | 0.0% | 2 | [False to True] |
| `reason_stated` | `str` | 28 | 0.0% | 28 | Reduce bureaucracy and managemen... |
| `company_revenue_2025_bn` | `float64` | 28 | 0.0% | 24 | [0.0 to 716.9] |
| `pre_layoff_headcount` | `int64` | 28 | 0.0% | 25 | [2500 to 1550000] |
| `stock_change_day_pct` | `float64` | 28 | 0.0% | 22 | [-2.1 to 5.8] |
| `simultaneous_ai_investment_bn` | `float64` | 28 | 0.0% | 15 | [0.0 to 115.0] |
| `roles_most_affected` | `str` | 28 | 0.0% | 27 | Middle management, program manag... |
| `replacement_roles` | `str` | 28 | 0.0% | 18 | AI engineers, data architects, A... |
| `ceo_quote` | `str` | 28 | 0.0% | 28 | Moving faster with fewer layers,... |
| `layoffs_2024` | `int64` | 28 | 0.0% | 9 | [0 to 6000] |
| `layoffs_2025` | `int64` | 28 | 0.0% | 13 | [0 to 14000] |
| `verified_source` | `str` | 28 | 0.0% | 15 | CNBC / NetworkWorld, CNBC / Crun... |
| `month` | `str` | 28 | 0.0% | 3 | January 2026, February 2026 |
| `quarter` | `str` | 28 | 0.0% | 1 | Q1 2026 |
| `region` | `str` | 28 | 0.0% | 3 | North America, Asia-Pacific |
| `layoff_size_category` | `str` | 28 | 0.0% | 4 | Mega (5K+), Large (2K-5K) |
| `stock_reaction` | `str` | 28 | 0.0% | 3 | Positive, Negative |
| `laid_off_vs_headcount_pct` | `float64` | 28 | 0.0% | 27 | [0.32 to 40.0] |
| `data_as_of` | `str` | 28 | 0.0% | 1 | March 18, 2026 |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `jobs_cut` | 3612.36 | 6546.59 | 50.00 | 989.50 | 1000.00 | 2050.00 | 30000.00 |
| `pct_workforce_cut` | 10.64 | 10.43 | 0.10 | 2.53 | 7.75 | 15.00 | 40.00 |
| `company_revenue_2025_bn` | 63.62 | 139.45 | 0.00 | 3.50 | 9.40 | 53.90 | 716.90 |
| `pre_layoff_headcount` | 107663.07 | 291533.92 | 2500.00 | 8750.00 | 18500.00 | 80500.00 | 1550000.00 |
| `stock_change_day_pct` | 0.83 | 1.74 | -2.10 | -0.33 | 0.65 | 1.85 | 5.80 |
| `simultaneous_ai_investment_bn` | 14.05 | 34.75 | 0.00 | 0.00 | 0.45 | 2.25 | 115.00 |
| `layoffs_2024` | 944.64 | 1615.51 | 0.00 | 0.00 | 0.00 | 1125.00 | 6000.00 |
| `layoffs_2025` | 1951.79 | 3328.48 | 0.00 | 0.00 | 500.00 | 1812.50 | 14000.00 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `company`. The primary dominant segment is **'Algoma Steel'** with **2 records**, followed by **'Amazon'** (1 records). This highlights significant categorical clustering within company.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `jobs_cut`. The empirical mean is **3,612.36** compared to a median of **1,000.00** (std: 6,546.59, min: 50.00, max: 30,000.00). The curve demonstrates a **right-skewed (positive skew)** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`company_revenue_2025_bn`** and **`pre_layoff_headcount`** (**r = +0.96**), proving a statistically significant dependency where increases in `company_revenue_2025_bn` correspond to increases in `pre_layoff_headcount`.

## Real-World Domain Inferences & Strategic Insights

### 1. Primary Attribute Distribution: `jobs_cut`
Across 28 records, `jobs_cut` displays an empirical mean of **3612.36** (std: 6546.59) with a range spanning [50 to 30000].

### 2. Categorical Segmentation Profile: `company`
The primary categorical attribute `company` comprises **27 unique categories**, led by **'Algoma Steel'**.

### 3. Data Completeness & Quality Integrity
Dataset integrity analysis confirms **0 total null values** (0.00% missing rate) and **0 duplicate rows**.

### 4. Strategic Application & Downstream Modeling
This dataset provides critical baseline features for cross-dataset joins on common key attributes.
