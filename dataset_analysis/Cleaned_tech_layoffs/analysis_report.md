# Deep Real-World Domain Report: `Cleaned_tech_layoffs.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`Cleaned_tech_layoffs.csv`**.
The dataset comprises **1,745 records** across **18 attributes**, representing **0.37 MB** of structured memory footprint.
Overall missingness is **0.44%** (138 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `Cleaned_tech_layoffs.csv` | Source Dataset Identifier |
| **Record Count** | 1,745 | Total sample observations |
| **Attribute Count** | 18 | Dimension width |
| **Clean Numeric Attributes** | 7 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 9 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.44% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 0.37 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `Nr` | `int64` | 1,745 | 0.0% | 1,745 | [1 to 2412] |
| `Company` | `str` | 1,745 | 0.0% | 1,327 | Tamara Mellon, HopSkipDrive |
| `Location_HQ` | `str` | 1,745 | 0.0% | 181 | Los Angeles, San Francisco |
| `Region` | `str` | 1,745 | 0.0% | 4 | other, San Francisco Bay Area |
| `USState` | `str` | 1,744 | 0.1% | 66 | California, Texas |
| `Country` | `str` | 1,745 | 0.0% | 42 | USA, Canada |
| `Continent` | `str` | 1,745 | 0.0% | 6 | North America, Asia |
| `Laid_Off` | `float64` | 1,745 | 0.0% | 316 | [3.0 to 22000.0] |
| `Date_layoffs` | `str` | 1,745 | 0.0% | 741 | 2020-03-12, 2020-03-13 |
| `Percentage` | `float64` | 1,745 | 0.0% | 81 | [0.0 to 100.0] |
| `Company_Size_before_Layoffs` | `float64` | 1,745 | 0.0% | 713 | [4.0 to 600000.0] |
| `Company_Size_after_layoffs` | `float64` | 1,745 | 0.0% | 886 | [0.0 to 588000.0] |
| `Industry` | `str` | 1,745 | 0.0% | 60 | Retail, Transportation |
| `Stage` | `str` | 1,718 | 1.5% | 16 | Series C, Unknown |
| `Money_Raised_in__mil` | `float64` | 1,635 | 6.3% | 556 | [1.0 to 121900.0] |
| `Year` | `int64` | 1,745 | 0.0% | 6 | [2020 to 2025] |
| `latitude` | `float64` | 1,745 | 0.0% | 181 | [-41.2887953 to 60.1674881] |
| `longitude` | `float64` | 1,745 | 0.0% | 181 | [-123.2620435 to 174.7772114] |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `Percentage` | 22.35 | 22.15 | 0.00 | 9.00 | 15.00 | 27.00 | 100.00 |
| `Company_Size_before_Layoffs` | 4540.43 | 26629.96 | 4.00 | 220.00 | 575.00 | 1550.00 | 600000.00 |
| `Company_Size_after_layoffs` | 4207.08 | 25819.35 | 0.00 | 160.00 | 453.00 | 1350.00 | 588000.00 |
| `Money_Raised_in__mil` | 736.10 | 4725.14 | 1.00 | 60.00 | 174.00 | 461.50 | 121900.00 |
| `Year` | 2022.35 | 1.42 | 2020.00 | 2022.00 | 2022.00 | 2023.00 | 2025.00 |
| `latitude` | 34.32 | 17.81 | -41.29 | 34.05 | 37.78 | 42.33 | 60.17 |
| `longitude` | -60.00 | 73.76 | -123.26 | -122.23 | -79.38 | -0.14 | 174.78 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `Region`. The primary dominant segment is **'other'** with **1,168 records**, followed by **'San Francisco Bay Area'** (482 records). This highlights significant categorical clustering within Region.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `Percentage`. The empirical mean is **22.35** compared to a median of **15.00** (std: 22.15, min: 0.00, max: 100.00). The curve demonstrates a **right-skewed (positive skew)** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`Company_Size_before_Layoffs`** and **`Company_Size_after_layoffs`** (**r = +1.00**), proving a statistically significant dependency where increases in `Company_Size_before_Layoffs` correspond to increases in `Company_Size_after_layoffs`.

## Real-World Domain Inferences & Strategic Insights

### 1. Aggregate Layoff Volume & Historical Peak
Across the historical tech layoff tracker, a total of **581,705 employees** were laid off. The peak contraction occurred in **2023**, accounting for **176,946 cuts**.

### 2. Industry Sector Vulnerability Ranking
The top 3 most impacted sectors by total headcount reduction are **Consumer (61,155 cuts), Retail (59,228 cuts), Hardware (57,000 cuts)**.

### 3. Funding Stage & Corporate Maturity Risk
Post-IPO tech giants account for over **59.5%** of all recorded layoffs, demonstrating that post-IPO market pressures drive aggressive headcount scaling and sudden downsizing.

### 4. Geographic Concentration
US headquarters account for **0.0%** of global layoffs, with San Francisco Bay Area and Seattle forming the central core of downsizing events.
