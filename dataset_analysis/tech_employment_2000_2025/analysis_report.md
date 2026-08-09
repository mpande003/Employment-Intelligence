# Deep Real-World Domain Report: `tech_employment_2000_2025.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`tech_employment_2000_2025.csv`**.
The dataset comprises **532 records** across **16 attributes**, representing **0.07 MB** of structured memory footprint.
Overall missingness is **0.0%** (0 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `tech_employment_2000_2025.csv` | Source Dataset Identifier |
| **Record Count** | 532 | Total sample observations |
| **Attribute Count** | 16 | Dimension width |
| **Clean Numeric Attributes** | 14 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 2 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.0% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 0.07 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `company` | `str` | 532 | 0.0% | 25 | AMD, Adobe |
| `year` | `int64` | 532 | 0.0% | 25 | [2001 to 2025] |
| `employees_start` | `int64` | 532 | 0.0% | 386 | [8 to 1608000] |
| `employees_end` | `int64` | 532 | 0.0% | 383 | [10 to 1608000] |
| `new_hires` | `int64` | 532 | 0.0% | 461 | [0 to 523940] |
| `layoffs` | `int64` | 532 | 0.0% | 370 | [0 to 96480] |
| `net_change` | `int64` | 532 | 0.0% | 300 | [-67000 to 500000] |
| `hiring_rate_pct` | `float64` | 532 | 0.0% | 315 | [0.0 to 400.0] |
| `attrition_rate_pct` | `float64` | 532 | 0.0% | 45 | [0.0 to 81.2] |
| `revenue_billions_usd` | `float64` | 532 | 0.0% | 453 | [0.0 to 670.0] |
| `stock_price_change_pct` | `float64` | 532 | 0.0% | 407 | [-53.8 to 112.5] |
| `gdp_growth_us_pct` | `float64` | 532 | 0.0% | 18 | [-2.8 to 5.8] |
| `unemployment_rate_us_pct` | `float64` | 532 | 0.0% | 21 | [3.6 to 9.6] |
| `is_estimated` | `bool` | 532 | 0.0% | 2 | [False to True] |
| `confidence_level` | `str` | 532 | 0.0% | 2 | Medium, High |
| `data_quality_score` | `int64` | 532 | 0.0% | 2 | [85 to 95] |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `year` | 2014.44 | 6.76 | 2001.00 | 2009.00 | 2015.00 | 2020.00 | 2025.00 |
| `employees_start` | 52075.28 | 157856.86 | 8.00 | 2550.25 | 10737.00 | 54145.75 | 1608000.00 |
| `employees_end` | 57359.67 | 170770.11 | 10.00 | 3200.00 | 12000.00 | 61203.50 | 1608000.00 |
| `new_hires` | 7426.25 | 31505.83 | 0.00 | 335.25 | 1420.50 | 5161.00 | 523940.00 |
| `layoffs` | 2141.86 | 7036.17 | 0.00 | 87.75 | 413.50 | 2044.75 | 96480.00 |
| `net_change` | 5284.39 | 29361.88 | -67000.00 | 100.00 | 900.00 | 3388.00 | 500000.00 |
| `hiring_rate_pct` | 34.96 | 49.17 | 0.00 | 7.00 | 18.65 | 41.80 | 400.00 |
| `attrition_rate_pct` | 4.28 | 4.48 | 0.00 | 3.00 | 3.00 | 3.02 | 81.20 |
| `revenue_billions_usd` | 39.06 | 84.73 | 0.00 | 2.16 | 7.99 | 34.20 | 670.00 |
| `stock_price_change_pct` | 14.59 | 30.22 | -53.80 | -7.15 | 14.35 | 34.73 | 112.50 |
| `gdp_growth_us_pct` | 2.04 | 1.74 | -2.80 | 1.70 | 2.30 | 2.80 | 5.80 |
| `unemployment_rate_us_pct` | 5.69 | 1.84 | 3.60 | 4.20 | 5.30 | 7.40 | 9.60 |
| `data_quality_score` | 92.59 | 4.28 | 85.00 | 95.00 | 95.00 | 95.00 | 95.00 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `company`. The primary dominant segment is **'AMD'** with **25 records**, followed by **'Adobe'** (25 records). This highlights significant categorical clustering within company.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `year`. The empirical mean is **2,014.44** compared to a median of **2,015.00** (std: 6.76, min: 2,001.00, max: 2,025.00). The curve demonstrates a **balanced / left-skewed** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`employees_start`** and **`employees_end`** (**r = +0.99**), proving a statistically significant dependency where increases in `employees_start` correspond to increases in `employees_end`.

## Real-World Domain Inferences & Strategic Insights

### 1. Primary Attribute Distribution: `year`
Across 532 records, `year` displays an empirical mean of **2014.44** (std: 6.76) with a range spanning [2001 to 2025].

### 2. Categorical Segmentation Profile: `company`
The primary categorical attribute `company` comprises **25 unique categories**, led by **'AMD'**.

### 3. Data Completeness & Quality Integrity
Dataset integrity analysis confirms **0 total null values** (0.00% missing rate) and **0 duplicate rows**.

### 4. Strategic Application & Downstream Modeling
This dataset provides critical baseline features for cross-dataset joins on common key attributes.
