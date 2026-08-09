# Deep Real-World Domain Report: `ai_index_main.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`ai_index_main.csv`**.
The dataset comprises **240 records** across **27 attributes**, representing **0.05 MB** of structured memory footprint.
Overall missingness is **0.0%** (0 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `ai_index_main.csv` | Source Dataset Identifier |
| **Record Count** | 240 | Total sample observations |
| **Attribute Count** | 27 | Dimension width |
| **Clean Numeric Attributes** | 23 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 1 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.0% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 0.05 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `country` | `str` | 240 | 0.0% | 20 | USA, China |
| `year` | `int64` | 240 | 0.0% | 12 | [2015 to 2026] |
| `ai_adoption_consumer` | `float64` | 240 | 0.0% | 224 | [44.5 to 100.0] |
| `ai_adoption_enterprise` | `float64` | 240 | 0.0% | 208 | [50.97 to 100.0] |
| `internet_penetration` | `float64` | 240 | 0.0% | 197 | [57.49 to 98.0] |
| `gdp_per_capita` | `float64` | 240 | 0.0% | 220 | [36734.73 to 80000.0] |
| `education_index` | `float64` | 240 | 0.0% | 30 | [0.66 to 0.95] |
| `tech_workforce_pct` | `float64` | 240 | 0.0% | 226 | [2.01 to 19.79] |
| `cloud_infrastructure` | `float64` | 240 | 0.0% | 222 | [51.08 to 100.0] |
| `data_availability` | `float64` | 240 | 0.0% | 227 | [51.18 to 100.0] |
| `ai_policy_score` | `float64` | 240 | 0.0% | 232 | [46.33 to 100.0] |
| `ai_startups_count` | `int64` | 240 | 0.0% | 237 | [2450 to 10496] |
| `ai_investment_billion_usd` | `float64` | 240 | 0.0% | 238 | [24.86 to 232.63] |
| `rd_spending_gdp_pct` | `float64` | 240 | 0.0% | 192 | [0.55 to 4.99] |
| `ai_research_papers` | `int64` | 240 | 0.0% | 240 | [14077 to 170318] |
| `stem_graduates_pct` | `float64` | 240 | 0.0% | 234 | [10.0 to 44.85] |
| `ai_talent_rank` | `int64` | 240 | 0.0% | 102 | [2 to 119] |
| `5g_coverage_pct` | `float64` | 240 | 0.0% | 165 | [57.25 to 100.0] |
| `data_center_count` | `int64` | 240 | 0.0% | 200 | [113 to 814] |
| `gpu_availability_index` | `float64` | 240 | 0.0% | 236 | [51.71 to 107.61] |
| `ai_regulation_score` | `float64` | 240 | 0.0% | 232 | [46.33 to 100.0] |
| `government_ai_spending` | `float64` | 240 | 0.0% | 237 | [24.54 to 175.07] |
| `adoption_gap` | `float64` | 240 | 0.0% | 204 | [0.0 to 11.91] |
| `ai_readiness_score` | `float64` | 240 | 0.0% | 215 | [51.42 to 87.5] |
| `ai_index_score` | `float64` | 240 | 0.0% | 233 | [54.1 to 99.11] |
| `ai_growth_rate` | `float64` | 240 | 0.0% | 221 | [-0.0989568241089539 to 0.1128226477935052] |
| `ai_global_rank` | `float64` | 240 | 0.0% | 20 | [1.0 to 20.0] |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `year` | 2020.50 | 3.46 | 2015.00 | 2017.75 | 2020.50 | 2023.25 | 2026.00 |
| `ai_adoption_consumer` | 75.05 | 13.61 | 44.50 | 66.17 | 76.02 | 85.46 | 100.00 |
| `ai_adoption_enterprise` | 82.96 | 12.99 | 50.97 | 74.75 | 85.08 | 93.84 | 100.00 |
| `internet_penetration` | 84.72 | 11.04 | 57.49 | 76.50 | 87.70 | 93.54 | 98.00 |
| `gdp_per_capita` | 64666.75 | 11753.35 | 36734.73 | 55520.76 | 67289.50 | 74415.49 | 80000.00 |
| `tech_workforce_pct` | 10.74 | 5.40 | 2.01 | 5.51 | 10.46 | 15.39 | 19.79 |
| `cloud_infrastructure` | 75.45 | 11.97 | 51.08 | 65.13 | 77.26 | 84.85 | 100.00 |
| `data_availability` | 77.72 | 12.55 | 51.18 | 67.06 | 79.98 | 87.55 | 100.00 |
| `ai_policy_score` | 73.16 | 12.63 | 46.33 | 62.49 | 74.59 | 81.74 | 100.00 |
| `ai_startups_count` | 5553.30 | 1678.70 | 2450.00 | 4220.75 | 5323.50 | 6784.00 | 10496.00 |
| `ai_investment_billion_usd` | 111.96 | 52.43 | 24.86 | 66.68 | 107.47 | 150.47 | 232.63 |
| `rd_spending_gdp_pct` | 2.69 | 1.24 | 0.55 | 1.56 | 2.71 | 3.71 | 4.99 |
| `ai_research_papers` | 70102.47 | 36513.79 | 14077.00 | 40274.00 | 64536.00 | 93015.75 | 170318.00 |
| `stem_graduates_pct` | 26.84 | 10.41 | 10.00 | 17.17 | 28.13 | 35.33 | 44.85 |
| `ai_talent_rank` | 58.30 | 32.85 | 2.00 | 31.00 | 58.00 | 84.25 | 119.00 |
| `5g_coverage_pct` | 88.22 | 11.93 | 57.25 | 81.03 | 90.13 | 100.00 | 100.00 |
| `data_center_count` | 406.39 | 161.66 | 113.00 | 285.00 | 398.50 | 520.75 | 814.00 |
| `ai_regulation_score` | 73.16 | 12.63 | 46.33 | 62.49 | 74.59 | 81.74 | 100.00 |
| `government_ai_spending` | 83.76 | 33.82 | 24.54 | 53.62 | 82.56 | 105.03 | 175.07 |
| `adoption_gap` | 7.91 | 2.70 | 0.00 | 5.98 | 7.83 | 10.18 | 11.91 |
| `ai_readiness_score` | 77.11 | 9.53 | 51.42 | 71.28 | 80.17 | 84.65 | 87.50 |
| `ai_growth_rate` | 0.01 | 0.03 | -0.10 | -0.01 | 0.01 | 0.03 | 0.11 |
| `ai_global_rank` | 10.50 | 5.78 | 1.00 | 5.75 | 10.50 | 15.25 | 20.00 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `country`. The primary dominant segment is **'USA'** with **12 records**, followed by **'China'** (12 records). This highlights significant categorical clustering within country.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `year`. The empirical mean is **2,020.50** compared to a median of **2,020.50** (std: 3.46, min: 2,015.00, max: 2,026.00). The curve demonstrates a **balanced / left-skewed** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`ai_policy_score`** and **`ai_regulation_score`** (**r = +1.00**), proving a statistically significant dependency where increases in `ai_policy_score` correspond to increases in `ai_regulation_score`.

## Real-World Domain Inferences & Strategic Insights

### 1. Primary Attribute Distribution: `year`
Across 240 records, `year` displays an empirical mean of **2020.50** (std: 3.46) with a range spanning [2015 to 2026].

### 2. Categorical Segmentation Profile: `country`
The primary categorical attribute `country` comprises **20 unique categories**, led by **'Bangladesh'**.

### 3. Data Completeness & Quality Integrity
Dataset integrity analysis confirms **0 total null values** (0.00% missing rate) and **0 duplicate rows**.

### 4. Strategic Application & Downstream Modeling
This dataset provides critical baseline features for cross-dataset joins on common key attributes.
