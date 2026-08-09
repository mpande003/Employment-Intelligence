# Deep Real-World Domain Report: `tech_hiring_trends_2025_2026.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`tech_hiring_trends_2025_2026.csv`**.
The dataset comprises **21 records** across **15 attributes**, representing **0.0 MB** of structured memory footprint.
Overall missingness is **0.0%** (0 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `tech_hiring_trends_2025_2026.csv` | Source Dataset Identifier |
| **Record Count** | 21 | Total sample observations |
| **Attribute Count** | 15 | Dimension width |
| **Clean Numeric Attributes** | 7 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 8 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.0% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 0.0 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `Company` | `str` | 21 | 0.0% | 21 | OpenAI, Google |
| `Role` | `str` | 21 | 0.0% | 21 | AI Research Scientist, ML Engine... |
| `Number_Positions` | `int64` | 21 | 0.0% | 19 | [45 to 200] |
| `Date_Posted` | `str` | 21 | 0.0% | 20 | 2026-02-01, 2026-02-08 |
| `Salary_Min` | `int64` | 21 | 0.0% | 13 | [110000 to 180000] |
| `Salary_Max` | `int64` | 21 | 0.0% | 18 | [175000 to 350000] |
| `Location` | `str` | 21 | 0.0% | 13 | San Francisco, CA, Mountain View... |
| `Country` | `str` | 21 | 0.0% | 3 | USA, Canada |
| `Remote` | `str` | 21 | 0.0% | 3 | Hybrid, Remote |
| `Skills_Required` | `str` | 21 | 0.0% | 21 | PyTorch, Transformers, NLP, Rese... |
| `Experience_Years` | `int64` | 21 | 0.0% | 7 | [2 to 8] |
| `Department` | `str` | 21 | 0.0% | 10 | Research, AI |
| `Year` | `int64` | 21 | 0.0% | 1 | [2026 to 2026] |
| `Month` | `int64` | 21 | 0.0% | 2 | [1 to 2] |
| `Salary_Average` | `float64` | 21 | 0.0% | 16 | [142500.0 to 265000.0] |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `Number_Positions` | 97.38 | 42.56 | 45.00 | 65.00 | 85.00 | 120.00 | 200.00 |
| `Salary_Min` | 145714.29 | 19703.15 | 110000.00 | 135000.00 | 145000.00 | 160000.00 | 180000.00 |
| `Salary_Max` | 238333.33 | 46296.15 | 175000.00 | 210000.00 | 230000.00 | 270000.00 | 350000.00 |
| `Experience_Years` | 4.33 | 1.43 | 2.00 | 3.00 | 4.00 | 5.00 | 8.00 |
| `Year` | 2026.00 | 0.00 | 2026.00 | 2026.00 | 2026.00 | 2026.00 | 2026.00 |
| `Month` | 1.52 | 0.51 | 1.00 | 1.00 | 2.00 | 2.00 | 2.00 |
| `Salary_Average` | 192023.81 | 32735.87 | 142500.00 | 172500.00 | 185000.00 | 215000.00 | 265000.00 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `Company`. The primary dominant segment is **'OpenAI'** with **1 records**, followed by **'Google'** (1 records). This highlights significant categorical clustering within Company.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `Number_Positions`. The empirical mean is **97.38** compared to a median of **85.00** (std: 42.56, min: 45.00, max: 200.00). The curve demonstrates a **right-skewed (positive skew)** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`Salary_Average`** and **`Salary_Max`** (**r = +1.00**), proving a statistically significant dependency where increases in `Salary_Average` correspond to increases in `Salary_Max`.

## Real-World Domain Inferences & Strategic Insights

### 1. Primary Attribute Distribution: `Number_Positions`
Across 21 records, `Number_Positions` displays an empirical mean of **97.38** (std: 42.56) with a range spanning [45 to 200].

### 2. Categorical Segmentation Profile: `Company`
The primary categorical attribute `Company` comprises **21 unique categories**, led by **'Adobe'**.

### 3. Data Completeness & Quality Integrity
Dataset integrity analysis confirms **0 total null values** (0.00% missing rate) and **0 duplicate rows**.

### 4. Strategic Application & Downstream Modeling
This dataset provides critical baseline features for cross-dataset joins on common key attributes.
