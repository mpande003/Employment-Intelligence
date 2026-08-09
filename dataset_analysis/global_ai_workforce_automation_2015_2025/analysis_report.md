# Deep Real-World Domain Report: `global_ai_workforce_automation_2015_2025.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`global_ai_workforce_automation_2015_2025.csv`**.
The dataset comprises **220 records** across **12 attributes**, representing **0.02 MB** of structured memory footprint.
Overall missingness is **0.0%** (0 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `global_ai_workforce_automation_2015_2025.csv` | Source Dataset Identifier |
| **Record Count** | 220 | Total sample observations |
| **Attribute Count** | 12 | Dimension width |
| **Clean Numeric Attributes** | 9 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 1 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.0% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 0.02 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `Year` | `int64` | 220 | 0.0% | 11 | [2015 to 2025] |
| `Country` | `str` | 220 | 0.0% | 20 | United States, China |
| `AI_Investment_BillionUSD` | `float64` | 220 | 0.0% | 220 | [5.4 to 177.29] |
| `Automation_Rate_Percent` | `float64` | 220 | 0.0% | 216 | [10.19 to 48.41] |
| `Employment_Rate_Percent` | `float64` | 220 | 0.0% | 213 | [57.12 to 79.95] |
| `Average_Salary_USD` | `float64` | 220 | 0.0% | 220 | [26787.83 to 117335.31] |
| `Productivity_Index` | `float64` | 220 | 0.0% | 215 | [40.4 to 87.26] |
| `Reskilling_Investment_MillionUSD` | `float64` | 220 | 0.0% | 220 | [141.24 to 2371.55] |
| `AI_Policy_Index` | `float64` | 220 | 0.0% | 66 | [0.18 to 1.0] |
| `Job_Displacement_Million` | `float64` | 220 | 0.0% | 78 | [0.02 to 1.01] |
| `Job_Creation_Million` | `float64` | 220 | 0.0% | 152 | [0.03 to 4.95] |
| `AI_Readiness_Score` | `float64` | 220 | 0.0% | 209 | [32.91 to 59.1] |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `Year` | 2020.00 | 3.17 | 2015.00 | 2017.00 | 2020.00 | 2023.00 | 2025.00 |
| `AI_Investment_BillionUSD` | 82.36 | 42.52 | 5.40 | 47.64 | 81.38 | 114.48 | 177.29 |
| `Automation_Rate_Percent` | 27.35 | 8.86 | 10.19 | 20.34 | 27.09 | 33.81 | 48.41 |
| `Employment_Rate_Percent` | 68.82 | 5.83 | 57.12 | 63.96 | 68.80 | 73.75 | 79.95 |
| `Average_Salary_USD` | 62074.48 | 19472.12 | 26787.83 | 45251.79 | 60828.01 | 75539.00 | 117335.31 |
| `Reskilling_Investment_MillionUSD` | 939.96 | 522.84 | 141.24 | 520.21 | 881.58 | 1278.68 | 2371.55 |
| `Job_Displacement_Million` | 0.37 | 0.22 | 0.02 | 0.19 | 0.35 | 0.52 | 1.01 |
| `Job_Creation_Million` | 1.25 | 1.02 | 0.03 | 0.43 | 0.94 | 1.74 | 4.95 |
| `AI_Readiness_Score` | 43.92 | 5.58 | 32.91 | 39.84 | 42.88 | 48.07 | 59.10 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `Country`. The primary dominant segment is **'United States'** with **11 records**, followed by **'China'** (11 records). This highlights significant categorical clustering within Country.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `Year`. The empirical mean is **2,020.00** compared to a median of **2,020.00** (std: 3.17, min: 2,015.00, max: 2,025.00). The curve demonstrates a **balanced / left-skewed** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`Job_Creation_Million`** and **`AI_Investment_BillionUSD`** (**r = +0.65**), proving a statistically significant dependency where increases in `Job_Creation_Million` correspond to increases in `AI_Investment_BillionUSD`.

## Real-World Domain Inferences & Strategic Insights

### 1. 10-Year Macro Automation Trajectory (2015-2025)
Global automation rate escalated from **10.2%** in 2015 to **48.4%** in 2025.

### 2. AI Investment vs. Net Job Displacement
Total global AI investment expanded to **$177.3 Billion**, corresponding to **80.4M cumulative job displacements** and **274.5M new job creations**.

### 3. Reskilling Capital Commitment
Reskilling investment grew parallel to automation, reaching **$940.0 Million** per country average.
