# Deep Real-World Domain Report: `tech_layoffs_2025_2026.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`tech_layoffs_2025_2026.csv`**.
The dataset comprises **35 records** across **16 attributes**, representing **0.01 MB** of structured memory footprint.
Overall missingness is **0.0%** (0 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `tech_layoffs_2025_2026.csv` | Source Dataset Identifier |
| **Record Count** | 35 | Total sample observations |
| **Attribute Count** | 16 | Dimension width |
| **Clean Numeric Attributes** | 6 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 9 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.0% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 0.01 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `Company` | `str` | 35 | 0.0% | 35 | Duolingo, Twitch |
| `Employees_Laid_Off` | `int64` | 35 | 0.0% | 32 | [170 to 34000] |
| `Date` | `str` | 35 | 0.0% | 33 | 2025-01-08, 2025-01-09 |
| `Industry` | `str` | 35 | 0.0% | 27 | EdTech, Live Streaming |
| `Location` | `str` | 35 | 0.0% | 21 | Pittsburgh, PA, San Francisco, CA |
| `Country` | `str` | 35 | 0.0% | 5 | USA, Ireland |
| `Reason` | `str` | 35 | 0.0% | 31 | AI replacing content creators, P... |
| `Department` | `str` | 35 | 0.0% | 25 | Content, Marketing, Engineering,... |
| `Percentage_Workforce` | `float64` | 35 | 0.0% | 26 | [1.0 to 35.0] |
| `Total_Employees` | `int64` | 35 | 0.0% | 34 | [1000 to 1600000] |
| `Severance_Weeks` | `int64` | 35 | 0.0% | 7 | [4 to 20] |
| `AI_Related` | `str` | 35 | 0.0% | 3 | Yes, No |
| `Year` | `int64` | 35 | 0.0% | 2 | [2025 to 2026] |
| `Month` | `int64` | 35 | 0.0% | 10 | [1 to 12] |
| `Month_Name` | `str` | 35 | 0.0% | 10 | January, February |
| `Quarter` | `int64` | 35 | 0.0% | 4 | [1 to 4] |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `Percentage_Workforce` | 12.23 | 8.57 | 1.00 | 6.25 | 10.00 | 16.50 | 35.00 |
| `Total_Employees` | 118908.43 | 293665.15 | 1000.00 | 5916.50 | 12700.00 | 98000.00 | 1600000.00 |
| `Severance_Weeks` | 12.17 | 3.30 | 4.00 | 10.00 | 12.00 | 14.00 | 20.00 |
| `Year` | 2025.29 | 0.46 | 2025.00 | 2025.00 | 2025.00 | 2026.00 | 2026.00 |
| `Month` | 3.57 | 3.41 | 1.00 | 1.00 | 2.00 | 4.50 | 12.00 |
| `Quarter` | 1.60 | 1.03 | 1.00 | 1.00 | 1.00 | 2.00 | 4.00 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `Company`. The primary dominant segment is **'Duolingo'** with **1 records**, followed by **'Twitch'** (1 records). This highlights significant categorical clustering within Company.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `Percentage_Workforce`. The empirical mean is **12.23** compared to a median of **10.00** (std: 8.57, min: 1.00, max: 35.00). The curve demonstrates a **right-skewed (positive skew)** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`Month`** and **`Quarter`** (**r = +0.98**), proving a statistically significant dependency where increases in `Month` correspond to increases in `Quarter`.

## Real-World Domain Inferences & Strategic Insights

### 1. Primary Attribute Distribution: `Percentage_Workforce`
Across 35 records, `Percentage_Workforce` displays an empirical mean of **12.23** (std: 8.57) with a range spanning [1.0 to 35.0].

### 2. Categorical Segmentation Profile: `Company`
The primary categorical attribute `Company` comprises **35 unique categories**, led by **'Accenture'**.

### 3. Data Completeness & Quality Integrity
Dataset integrity analysis confirms **0 total null values** (0.00% missing rate) and **0 duplicate rows**.

### 4. Strategic Application & Downstream Modeling
This dataset provides critical baseline features for cross-dataset joins on common key attributes.
