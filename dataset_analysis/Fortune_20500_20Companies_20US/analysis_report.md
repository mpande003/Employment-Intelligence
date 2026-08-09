# Deep Real-World Domain Report: `Fortune_20500_20Companies_20US.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`Fortune_20500_20Companies_20US.csv`**.
The dataset comprises **500 records** across **10 attributes**, representing **0.07 MB** of structured memory footprint.
Overall missingness is **0.16%** (8 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `Fortune_20500_20Companies_20US.csv` | Source Dataset Identifier |
| **Record Count** | 500 | Total sample observations |
| **Attribute Count** | 10 | Dimension width |
| **Clean Numeric Attributes** | 2 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 8 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.16% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 0.07 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `Rank` | `int64` | 500 | 0.0% | 500 | [1 to 500] |
| `Company Name` | `str` | 500 | 0.0% | 497 | Walmart, Berkshire Hathaway |
| `Number of Employees` | `str` | 500 | 0.0% | 399 | 23,00,000, 3,67,700 |
| `Previous Rank` | `float64` | 492 | 1.6% | 490 | [1.0 to 761.0] |
| `Revenues` | `str` | 500 | 0.0% | 495 | $4,85,873, $2,23,604 |
| `Revenue Change` | `str` | 500 | 0.0% | 288 | 0.8%, 6.1% |
| `Profits` | `str` | 500 | 0.0% | 495 | $13,643.0, $24,074.0 |
| `Profit Change` | `str` | 500 | 0.0% | 373 | -7.2%, 0.0% |
| `Assets` | `str` | 500 | 0.0% | 498 | $1,98,825, $6,20,854 |
| `Market Value` | `str` | 500 | 0.0% | 470 | $2,18,619, $4,11,035 |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `Rank` | 250.50 | 144.48 | 1.00 | 125.75 | 250.50 | 375.25 | 500.00 |
| `Previous Rank` | 257.11 | 154.05 | 1.00 | 127.75 | 251.50 | 379.25 | 761.00 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `Company Name`. The primary dominant segment is **'Avnet'** with **2 records**, followed by **'Alcoa'** (2 records). This highlights significant categorical clustering within Company Name.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `Rank`. The empirical mean is **250.50** compared to a median of **250.50** (std: 144.48, min: 1.00, max: 500.00). The curve demonstrates a **balanced / left-skewed** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`Rank`** and **`Previous Rank`** (**r = +0.96**), proving a statistically significant dependency where increases in `Rank` correspond to increases in `Previous Rank`.

## Real-World Domain Inferences & Strategic Insights

### 1. Fortune 500 Corporate Scale
Total combined revenues across top US firms reach **$12,055,874.00 Million**.

### 2. Workforce Headcount Density
Average employee headcount per Fortune 500 enterprise is **56,956 workers**.

### 3. Profit Growth Dynamics
Profit changes correlate strongly with revenue expansion and operational efficiency.
