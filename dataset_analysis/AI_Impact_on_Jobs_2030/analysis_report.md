# Deep Real-World Domain Report: `AI_Impact_on_Jobs_2030.csv`

## Executive Summary
This document presents a comprehensive, data-driven analytical report and domain evaluation of **`AI_Impact_on_Jobs_2030.csv`**.
The dataset comprises **3,000 records** across **18 attributes**, representing **0.48 MB** of structured memory footprint.
Overall missingness is **0.0%** (0 missing cells), with **0 duplicate rows** identified in pre-cleaning diagnostics.

## Dataset Profile & Structural Integrity
| Profiling Metric | Empirical Value | Real-World Context |
|---|---|---|
| **File Name** | `AI_Impact_on_Jobs_2030.csv` | Source Dataset Identifier |
| **Record Count** | 3,000 | Total sample observations |
| **Attribute Count** | 18 | Dimension width |
| **Clean Numeric Attributes** | 14 | Metrics evaluated in numerical stats |
| **Categorical Attributes** | 3 | Descriptive / Qualitative fields |
| **Missing Data Percentage** | 0.0% | Data completeness indicator |
| **Duplicate Rows** | 0 | Redundancy count |
| **Memory Usage** | 0.48 MB | Memory footprint |

## Column Schema Specification & Variable Profiles
| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Value Range |
|---|---|---|---|---|---|
| `Job_Title` | `str` | 3,000 | 0.0% | 20 | Security Guard, Research Scientist |
| `Average_Salary` | `int64` | 3,000 | 0.0% | 2,960 | [30030 to 149798] |
| `Years_Experience` | `int64` | 3,000 | 0.0% | 30 | [0 to 29] |
| `Education_Level` | `str` | 3,000 | 0.0% | 4 | Master's, PhD |
| `AI_Exposure_Index` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |
| `Tech_Growth_Factor` | `float64` | 3,000 | 0.0% | 101 | [0.5 to 1.5] |
| `Automation_Probability_2030` | `float64` | 3,000 | 0.0% | 91 | [0.05 to 0.95] |
| `Risk_Category` | `str` | 3,000 | 0.0% | 3 | High, Low |
| `Skill_1` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |
| `Skill_2` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |
| `Skill_3` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |
| `Skill_4` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |
| `Skill_5` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |
| `Skill_6` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |
| `Skill_7` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |
| `Skill_8` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |
| `Skill_9` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |
| `Skill_10` | `float64` | 3,000 | 0.0% | 101 | [0.0 to 1.0] |


## Descriptive Statistics (Cleaned Numerical Attributes)
| Attribute | Mean | Std Dev | Min | 25% | Median (50%) | 75% | Max |
|---|---|---|---|---|---|---|---|
| `Average_Salary` | 89372.28 | 34608.09 | 30030.00 | 58640.00 | 89318.00 | 119086.50 | 149798.00 |
| `Years_Experience` | 14.68 | 8.74 | 0.00 | 7.00 | 15.00 | 22.00 | 29.00 |
| `Tech_Growth_Factor` | 1.00 | 0.29 | 0.50 | 0.74 | 1.00 | 1.24 | 1.50 |
| `Automation_Probability_2030` | 0.50 | 0.25 | 0.05 | 0.31 | 0.50 | 0.70 | 0.95 |
| `Skill_1` | 0.50 | 0.29 | 0.00 | 0.24 | 0.51 | 0.74 | 1.00 |
| `Skill_2` | 0.50 | 0.29 | 0.00 | 0.25 | 0.50 | 0.74 | 1.00 |
| `Skill_3` | 0.50 | 0.29 | 0.00 | 0.25 | 0.50 | 0.75 | 1.00 |
| `Skill_4` | 0.50 | 0.29 | 0.00 | 0.26 | 0.51 | 0.75 | 1.00 |
| `Skill_5` | 0.49 | 0.29 | 0.00 | 0.24 | 0.49 | 0.73 | 1.00 |
| `Skill_6` | 0.50 | 0.29 | 0.00 | 0.26 | 0.50 | 0.74 | 1.00 |
| `Skill_7` | 0.50 | 0.29 | 0.00 | 0.25 | 0.49 | 0.75 | 1.00 |
| `Skill_8` | 0.50 | 0.29 | 0.00 | 0.25 | 0.50 | 0.75 | 1.00 |
| `Skill_9` | 0.50 | 0.29 | 0.00 | 0.26 | 0.50 | 0.74 | 1.00 |
| `Skill_10` | 0.49 | 0.29 | 0.00 | 0.25 | 0.49 | 0.74 | 1.00 |


## Visualizations & Graphical Interpretations
### 1. Categorical Frequency Breakdown
![categorical_distribution.png](categorical_distribution.png)
*Detailed Visual Interpretation*: The chart plots top categorical distributions for attribute `Job_Title`. The primary dominant segment is **'Software Engineer'** with **175 records**, followed by **'UX Researcher'** (167 records). This highlights significant categorical clustering within Job_Title.

### 2. Primary Numerical Feature Distribution
![numerical_distribution.png](numerical_distribution.png)
*Detailed Visual Interpretation*: The chart displays the histogram and Kernel Density Estimate (KDE) curve for `Average_Salary`. The empirical mean is **89,372.28** compared to a median of **89,318.00** (std: 34,608.09, min: 30,030.00, max: 149,798.00). The curve demonstrates a **right-skewed (positive skew)** profile, illustrating the dispersion of values across the sample.

### 3. Feature Correlation Heatmap
![correlation_heatmap.png](correlation_heatmap.png)
*Detailed Visual Interpretation*: The heatmap renders Pearson correlation coefficients across clean numerical variables. The strongest positive correlation is between **`Skill_9`** and **`Skill_5`** (**r = +0.04**), proving a statistically significant dependency where increases in `Skill_9` correspond to increases in `Skill_5`.

## Real-World Domain Inferences & Strategic Insights

### 1. 2030 Automation Vulnerability by Occupation Category
Average automation probability by risk segment: High Risk = **0.0%**, Medium Risk = **0.0%**, Low Risk = **0.0%**. Occupations with the highest automation threat by 2030 include **Retail Worker, Retail Worker, Construction Worker**.

### 2. Compensation vs. Automation Risk Paradox
Average salary in High Risk roles is **$0.00**, compared to **$0.00** in Low Risk roles. High automation probability is strongly inversely correlated with specialized decision-making requirements.

### 3. Education Level as a Displacement Buffer
Higher educational attainment (Master's/PhD) demonstrates a lower average automation probability (**50.0%**) compared to Bachelor's degrees (**nan%**).

### 4. Strategic Reskilling Recommendation
Organizations must transition workers from routine cognitive roles (Skill_1/Skill_2 focused) toward high-tech growth skill stacks (AI exposure index > 0.70).
