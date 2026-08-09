# Dataset Inventory & Schema Specification

This document provides a comprehensive inventory and pre-cleaning schema catalog of all 22 datasets in `Datasets to work upon`.

## Executive Summary

- **Total Datasets Cataloged**: 22
- **Total Combined Records**: 191,102
- **Total Dataset Columns**: 337

## Common Key Matrix

| Key Domain | Common Column Names | Primary Datasets Containing Key |
|---|---|---|
| **Company** | `Company`, `company`, `company_name`, `Company Name` | `tech_layoffs_hiring_trends_elite_v2`, `tech_employment_2000_2025`, `Cleaned_tech_layoffs`, `tech_layoffs_2026_tracker`, `india_job_market_2024_2026`, `Forbes_2000_Companies_2026`, `Fortune_20500_20Companies_20US`, `job_skills` |
| **Industry / Sector** | `Industry`, `industry`, `sector`, `Category` | `tech_layoffs_hiring_trends_elite_v2`, `ai_company_adoption`, `ai_job_market_insights`, `Cleaned_tech_layoffs`, `india_job_market_2024_2026`, `Forbes_2000_Companies_2026` |
| **Job Title / Role** | `Job_Title`, `job_title`, `Title`, `Role`, `job_role`, `top_hiring_role` | `AI_Impact_on_Jobs_2030`, `ai_job_market_insights`, `india_job_market_2024_2026`, `job_market`, `student_placement_salary_elite_v2`, `tech_hiring_trends_2025_2026` |
| **Skills** | `Required_Skills`, `Skills_Required`, `skills`, `Skills`, `Transferable_Skills` | `ai_job_market_insights`, `india_job_market_2024_2026`, `job_market`, `coursera_course_dataset_v3`, `tech_hiring_trends_2025_2026`, `career_skills_transition_matrix` |
| **Geography** | `Country`, `country`, `Location`, `City`, `Region` | `ai_company_adoption`, `Cleaned_tech_layoffs`, `global_ai_workforce_automation_2015_2025`, `india_job_market_2024_2026`, `country_ai_index`, `ai_index_main` |
| **Temporal** | `Year`, `year`, `Date`, `layoff_date`, `survey_year`, `Posting_date` | `tech_employment_2000_2025`, `ai_company_adoption`, `Cleaned_tech_layoffs`, `tech_layoffs_2026_tracker`, `global_ai_workforce_automation_2015_2025` |

## Detailed Dataset Inventory

### `AI_Impact_on_Jobs_2030.csv`
- **Dimensions**: 3,000 rows × 18 columns
- **Memory Usage**: 0.48 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Job_Title` | `str` | 3,000 | 0.0% | 20 | Security Guard, Research Scientist |
| `Average_Salary` | `int64` | 3,000 | 0.0% | 2,960 | Range: [30030 to 149798] |
| `Years_Experience` | `int64` | 3,000 | 0.0% | 30 | Range: [0 to 29] |
| `Education_Level` | `str` | 3,000 | 0.0% | 4 | Master's, PhD |
| `AI_Exposure_Index` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |
| `Tech_Growth_Factor` | `float64` | 3,000 | 0.0% | 101 | Range: [0.5 to 1.5] |
| `Automation_Probability_2030` | `float64` | 3,000 | 0.0% | 91 | Range: [0.05 to 0.95] |
| `Risk_Category` | `str` | 3,000 | 0.0% | 3 | High, Low |
| `Skill_1` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |
| `Skill_2` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |
| `Skill_3` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |
| `Skill_4` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |
| `Skill_5` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |
| `Skill_6` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |
| `Skill_7` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |
| `Skill_8` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |
| `Skill_9` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |
| `Skill_10` | `float64` | 3,000 | 0.0% | 101 | Range: [0.0 to 1.0] |


### `Cleaned_tech_layoffs.csv`
- **Dimensions**: 1,745 rows × 18 columns
- **Memory Usage**: 0.37 MB
- **Missing Values**: 138 (0.44%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Nr` | `int64` | 1,745 | 0.0% | 1,745 | Range: [1 to 2412] |
| `Company` | `str` | 1,745 | 0.0% | 1,327 | Tamara Mellon, HopSkipDrive |
| `Location_HQ` | `str` | 1,745 | 0.0% | 181 | Los Angeles, San Francisco |
| `Region` | `str` | 1,745 | 0.0% | 4 | other, San Francisco Bay Area |
| `USState` | `str` | 1,744 | 0.1% | 66 | California, Texas |
| `Country` | `str` | 1,745 | 0.0% | 42 | USA, Canada |
| `Continent` | `str` | 1,745 | 0.0% | 6 | North America, Asia |
| `Laid_Off` | `float64` | 1,745 | 0.0% | 316 | Range: [3.0 to 22000.0] |
| `Date_layoffs` | `str` | 1,745 | 0.0% | 741 | 2020-03-12, 2020-03-13 |
| `Percentage` | `float64` | 1,745 | 0.0% | 81 | Range: [0.0 to 100.0] |
| `Company_Size_before_Layoffs` | `float64` | 1,745 | 0.0% | 713 | Range: [4.0 to 600000.0] |
| `Company_Size_after_layoffs` | `float64` | 1,745 | 0.0% | 886 | Range: [0.0 to 588000.0] |
| `Industry` | `str` | 1,745 | 0.0% | 60 | Retail, Transportation |
| `Stage` | `str` | 1,718 | 1.5% | 16 | Series C, Unknown |
| `Money_Raised_in__mil` | `float64` | 1,635 | 6.3% | 556 | Range: [1.0 to 121900.0] |
| `Year` | `int64` | 1,745 | 0.0% | 6 | Range: [2020 to 2025] |
| `latitude` | `float64` | 1,745 | 0.0% | 181 | Range: [-41.2887953 to 60.1674881] |
| `longitude` | `float64` | 1,745 | 0.0% | 181 | Range: [-123.2620435 to 174.7772114] |


### `Forbes_2000_Companies_2026.csv`
- **Dimensions**: 2,000 rows × 8 columns
- **Memory Usage**: 0.22 MB
- **Missing Values**: 2 (0.01%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Rank` | `int64` | 2,000 | 0.0% | 1,702 | Range: [1 to 2000] |
| `Company` | `str` | 2,000 | 0.0% | 2,000 | JPMorganChase, Amazon |
| `Headquarters` | `str` | 2,000 | 0.0% | 671 | New York, United States, Seattle, Uni... |
| `Industry` | `str` | 1,999 | 0.1% | 27 | Banking, Retailing |
| `Sales ($B)` | `float64` | 2,000 | 0.0% | 1,628 | Range: [0.079 to 742.78] |
| `Profit ($B)` | `float64` | 2,000 | 0.0% | 1,363 | Range: [0.0001 to 160.21] |
| `Assets ($B)` | `float64` | 2,000 | 0.0% | 1,813 | Range: [0.427 to 8070.0] |
| `Market Value ($B)` | `float64` | 1,999 | 0.1% | 1,753 | Range: [0.03 to 5480.0] |


### `Fortune_20500_20Companies_20US.csv`
- **Dimensions**: 500 rows × 10 columns
- **Memory Usage**: 0.07 MB
- **Missing Values**: 8 (0.16%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Rank` | `int64` | 500 | 0.0% | 500 | Range: [1 to 500] |
| `Company Name` | `str` | 500 | 0.0% | 497 | Walmart, Berkshire Hathaway |
| `Number of Employees` | `str` | 500 | 0.0% | 399 | 23,00,000, 3,67,700 |
| `Previous Rank` | `float64` | 492 | 1.6% | 490 | Range: [1.0 to 761.0] |
| `Revenues` | `str` | 500 | 0.0% | 495 | $4,85,873, $2,23,604 |
| `Revenue Change` | `str` | 500 | 0.0% | 288 | 0.8%, 6.1% |
| `Profits` | `str` | 500 | 0.0% | 495 | $13,643.0, $24,074.0 |
| `Profit Change` | `str` | 500 | 0.0% | 373 | -7.2%, 0.0% |
| `Assets` | `str` | 500 | 0.0% | 498 | $1,98,825, $6,20,854 |
| `Market Value` | `str` | 500 | 0.0% | 470 | $2,18,619, $4,11,035 |


### `ai_company_adoption.csv`
- **Dimensions**: 150,000 rows × 43 columns
- **Memory Usage**: 66.65 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `response_id` | `int64` | 150,000 | 0.0% | 150,000 | Range: [1 to 160000] |
| `company_id` | `str` | 150,000 | 0.0% | 10,000 | COMP-00001, COMP-00002 |
| `survey_year` | `int64` | 150,000 | 0.0% | 4 | Range: [2023 to 2026] |
| `quarter` | `str` | 150,000 | 0.0% | 4 | Q1, Q2 |
| `country` | `str` | 150,000 | 0.0% | 30 | Italy, UK |
| `region` | `str` | 150,000 | 0.0% | 6 | Europe, North America |
| `industry` | `str` | 150,000 | 0.0% | 9 | Education, Finance |
| `company_size` | `str` | 150,000 | 0.0% | 3 | Startup, Enterprise |
| `num_employees` | `int64` | 150,000 | 0.0% | 2,850 | Range: [10 to 19970] |
| `annual_revenue_usd_millions` | `float64` | 150,000 | 0.0% | 8,688 | Range: [1.01 to 9996.73] |
| `company_founding_year` | `int64` | 150,000 | 0.0% | 33 | Range: [1990 to 2022] |
| `company_age` | `int64` | 150,000 | 0.0% | 36 | Range: [1 to 36] |
| `company_age_group` | `str` | 150,000 | 0.0% | 4 | 16-30 years, 30+ years |
| `ai_adoption_rate` | `float64` | 150,000 | 0.0% | 7,829 | Range: [0.0 to 100.0] |
| `ai_adoption_stage` | `str` | 150,000 | 0.0% | 4 | pilot, partial |
| `years_using_ai` | `int64` | 150,000 | 0.0% | 11 | Range: [0 to 10] |
| `ai_primary_tool` | `str` | 150,000 | 0.0% | 6 | ChatGPT, Custom Internal AI |
| `num_ai_tools_used` | `int64` | 150,000 | 0.0% | 6 | Range: [1 to 6] |
| `ai_use_case` | `str` | 150,000 | 0.0% | 8 | Customer Support, Software Development |
| `ai_projects_active` | `int64` | 150,000 | 0.0% | 21 | Range: [0 to 20] |
| `ai_training_hours` | `float64` | 150,000 | 0.0% | 6,635 | Range: [0.0 to 80.0] |
| `ai_budget_percentage` | `float64` | 150,000 | 0.0% | 2,258 | Range: [0.0 to 25.0] |
| `ai_maturity_score` | `float64` | 150,000 | 0.0% | 847 | Range: [0.0 to 0.904] |
| `ai_failure_rate` | `float64` | 150,000 | 0.0% | 3,760 | Range: [0.0 to 40.0] |
| `ai_investment_per_employee` | `float64` | 150,000 | 0.0% | 148,339 | Range: [0.0 to 1898315.75] |
| `regulatory_compliance_score` | `int64` | 150,000 | 0.0% | 61 | Range: [40 to 100] |
| `data_privacy_level` | `str` | 150,000 | 0.0% | 3 | Medium, High |
| `ai_ethics_committee` | `str` | 150,000 | 0.0% | 2 | No, Yes |
| `ai_risk_management_score` | `int64` | 150,000 | 0.0% | 56 | Range: [40 to 98] |
| `remote_work_percentage` | `float64` | 150,000 | 0.0% | 8,115 | Range: [0.0 to 100.0] |
| `employee_satisfaction_score` | `float64` | 150,000 | 0.0% | 604 | Range: [2.1 to 9.2] |
| `task_automation_rate` | `float64` | 150,000 | 0.0% | 4,831 | Range: [0.0 to 59.63] |
| `time_saved_per_week` | `float64` | 150,000 | 0.0% | 1,655 | Range: [0.0 to 19.15] |
| `productivity_change_percent` | `float64` | 150,000 | 0.0% | 2,816 | Range: [0.0 to 34.36] |
| `jobs_displaced` | `int64` | 150,000 | 0.0% | 1,723 | Range: [0 to 2417] |
| `jobs_created` | `int64` | 150,000 | 0.0% | 1,651 | Range: [0 to 1980] |
| `reskilled_employees` | `int64` | 150,000 | 0.0% | 2,610 | Range: [0 to 3881] |
| `revenue_growth_percent` | `float64` | 150,000 | 0.0% | 2,742 | Range: [-5.0 to 30.0] |
| `cost_reduction_percent` | `float64` | 150,000 | 0.0% | 1,712 | Range: [0.0 to 20.79] |
| `innovation_score` | `int64` | 150,000 | 0.0% | 53 | Range: [40 to 97] |
| `customer_satisfaction` | `float64` | 150,000 | 0.0% | 773 | Range: [1.0 to 9.76] |
| `survey_source` | `str` | 150,000 | 0.0% | 4 | WEF Survey, McKinsey Report |
| `data_collection_method` | `str` | 150,000 | 0.0% | 4 | API Scrape, Phone Interview |


### `ai_index_main.csv`
- **Dimensions**: 240 rows × 27 columns
- **Memory Usage**: 0.05 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `country` | `str` | 240 | 0.0% | 20 | USA, China |
| `year` | `int64` | 240 | 0.0% | 12 | Range: [2015 to 2026] |
| `ai_adoption_consumer` | `float64` | 240 | 0.0% | 224 | Range: [44.5 to 100.0] |
| `ai_adoption_enterprise` | `float64` | 240 | 0.0% | 208 | Range: [50.97 to 100.0] |
| `internet_penetration` | `float64` | 240 | 0.0% | 197 | Range: [57.49 to 98.0] |
| `gdp_per_capita` | `float64` | 240 | 0.0% | 220 | Range: [36734.73 to 80000.0] |
| `education_index` | `float64` | 240 | 0.0% | 30 | Range: [0.66 to 0.95] |
| `tech_workforce_pct` | `float64` | 240 | 0.0% | 226 | Range: [2.01 to 19.79] |
| `cloud_infrastructure` | `float64` | 240 | 0.0% | 222 | Range: [51.08 to 100.0] |
| `data_availability` | `float64` | 240 | 0.0% | 227 | Range: [51.18 to 100.0] |
| `ai_policy_score` | `float64` | 240 | 0.0% | 232 | Range: [46.33 to 100.0] |
| `ai_startups_count` | `int64` | 240 | 0.0% | 237 | Range: [2450 to 10496] |
| `ai_investment_billion_usd` | `float64` | 240 | 0.0% | 238 | Range: [24.86 to 232.63] |
| `rd_spending_gdp_pct` | `float64` | 240 | 0.0% | 192 | Range: [0.55 to 4.99] |
| `ai_research_papers` | `int64` | 240 | 0.0% | 240 | Range: [14077 to 170318] |
| `stem_graduates_pct` | `float64` | 240 | 0.0% | 234 | Range: [10.0 to 44.85] |
| `ai_talent_rank` | `int64` | 240 | 0.0% | 102 | Range: [2 to 119] |
| `5g_coverage_pct` | `float64` | 240 | 0.0% | 165 | Range: [57.25 to 100.0] |
| `data_center_count` | `int64` | 240 | 0.0% | 200 | Range: [113 to 814] |
| `gpu_availability_index` | `float64` | 240 | 0.0% | 236 | Range: [51.71 to 107.61] |
| `ai_regulation_score` | `float64` | 240 | 0.0% | 232 | Range: [46.33 to 100.0] |
| `government_ai_spending` | `float64` | 240 | 0.0% | 237 | Range: [24.54 to 175.07] |
| `adoption_gap` | `float64` | 240 | 0.0% | 204 | Range: [0.0 to 11.91] |
| `ai_readiness_score` | `float64` | 240 | 0.0% | 215 | Range: [51.42 to 87.5] |
| `ai_index_score` | `float64` | 240 | 0.0% | 233 | Range: [54.1 to 99.11] |
| `ai_growth_rate` | `float64` | 240 | 0.0% | 221 | Range: [-0.0989568241089539 to 0.1128226477935052] |
| `ai_global_rank` | `float64` | 240 | 0.0% | 20 | Range: [1.0 to 20.0] |


### `ai_job_market_insights.csv`
- **Dimensions**: 500 rows × 10 columns
- **Memory Usage**: 0.07 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Job_Title` | `str` | 500 | 0.0% | 10 | Cybersecurity Analyst, Marketing Spec... |
| `Industry` | `str` | 500 | 0.0% | 10 | Entertainment, Technology |
| `Company_Size` | `str` | 500 | 0.0% | 3 | Small, Large |
| `Location` | `str` | 500 | 0.0% | 10 | Dubai, Singapore |
| `AI_Adoption_Level` | `str` | 500 | 0.0% | 3 | Medium, Low |
| `Automation_Risk` | `str` | 500 | 0.0% | 3 | High, Low |
| `Required_Skills` | `str` | 500 | 0.0% | 10 | UX/UI Design, Marketing |
| `Salary_USD` | `float64` | 500 | 0.0% | 500 | Range: [31969.52634612842 to 155209.82161382848] |
| `Remote_Friendly` | `str` | 500 | 0.0% | 2 | Yes, No |
| `Job_Growth_Projection` | `str` | 500 | 0.0% | 3 | Growth, Decline |


### `amazon_jobs_dataset.csv`
- **Dimensions**: 3,493 rows × 7 columns
- **Memory Usage**: 10.13 MB
- **Missing Values**: 27 (0.11%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Unnamed: 0` | `int64` | 3,493 | 0.0% | 3,493 | Range: [0 to 3492] |
| `Title` | `str` | 3,493 | 0.0% | 1,558 | Software Development Manager, Softwar... |
| `location` | `str` | 3,493 | 0.0% | 90 | US, WA, Seattle , IN, KA, Bangalore  |
| `Posting_date` | `str` | 3,493 | 0.0% | 452 | March  1, 2018, February 28, 2018 |
| `DESCRIPTION` | `str` | 3,484 | 0.3% | 2,505 | You are an experienced hands-on manag... |
| `BASIC QUALIFICATIONS` | `str` | 3,484 | 0.3% | 2,509 | · Proven track record of hiring and m... |
| `PREFERRED QUALIFICATIONS` | `str` | 3,484 | 0.3% | 2,410 | · Experience building extremely high ... |


### `career_skills_transition_matrix.csv`
- **Dimensions**: 12 rows × 7 columns
- **Memory Usage**: 0.0 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Old_Role` | `str` | 12 | 0.0% | 12 | Customer Support Agent, Content Writer |
| `New_Role` | `str` | 12 | 0.0% | 12 | AI Prompt Engineer, AI Content Strate... |
| `Transferable_Skills` | `str` | 12 | 0.0% | 12 | Communication, Problem-solving, Produ... |
| `Skills_Gap` | `str` | 12 | 0.0% | 12 | Prompt Engineering, API Integration, ... |
| `Reskilling_Time_Months` | `int64` | 12 | 0.0% | 6 | Range: [2 to 7] |
| `Success_Rate` | `int64` | 12 | 0.0% | 11 | Range: [50 to 80] |
| `Companies_Offering` | `str` | 12 | 0.0% | 12 | Salesforce, Zendesk, Intercom, Adobe,... |


### `country_ai_index.csv`
- **Dimensions**: 30 rows × 8 columns
- **Memory Usage**: 0.0 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `country` | `str` | 30 | 0.0% | 30 | USA, Canada |
| `region` | `str` | 30 | 0.0% | 6 | North America, Europe |
| `gdp_per_capita` | `float64` | 30 | 0.0% | 30 | Range: [5618.81 to 72930.1] |
| `internet_penetration` | `float64` | 30 | 0.0% | 30 | Range: [56.4 to 96.78] |
| `digital_maturity_index` | `float64` | 30 | 0.0% | 30 | Range: [59.1 to 92.82] |
| `country_ai_policy` | `str` | 30 | 0.0% | 3 | Moderate, Strict |
| `ai_patent_filings_2024` | `int64` | 30 | 0.0% | 30 | Range: [191 to 19952] |
| `ai_researchers_per_million` | `float64` | 30 | 0.0% | 30 | Range: [55.23 to 501.2] |


### `coursera_course_dataset_v2_no_null.csv`
- **Dimensions**: 623 rows × 7 columns
- **Memory Usage**: 0.23 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Unnamed: 0` | `int64` | 623 | 0.0% | 623 | Range: [0 to 738] |
| `Title` | `str` | 623 | 0.0% | 623 | Google Cybersecurity, Google Data Ana... |
| `Organization` | `str` | 623 | 0.0% | 115 | Google, IBM |
| `Skills` | `str` | 623 | 0.0% | 601 |  Network Security, Python Programming... |
| `Ratings` | `float64` | 623 | 0.0% | 15 | Range: [2.8 to 5.0] |
| `Review counts` | `str` | 623 | 0.0% | 507 | 4.8(20K reviews), 4.8(137K reviews) |
| `Metadata` | `str` | 623 | 0.0% | 22 | Beginner · Professional Certificate ·... |


### `coursera_course_dataset_v3.csv`
- **Dimensions**: 623 rows × 12 columns
- **Memory Usage**: 0.84 MB
- **Missing Values**: 677 (9.06%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Unnamed: 0` | `int64` | 623 | 0.0% | 623 | Range: [0 to 628] |
| `Title` | `str` | 623 | 0.0% | 623 | Google Cybersecurity, Google Data Ana... |
| `Organization` | `str` | 623 | 0.0% | 115 | Google, IBM |
| `Skills` | `str` | 623 | 0.0% | 601 |  Network Security, Python Programming... |
| `Ratings` | `float64` | 623 | 0.0% | 15 | Range: [2.8 to 5.0] |
| `course_url` | `str` | 403 | 35.3% | 403 | https://www.coursera.org/professional... |
| `course_students_enrolled` | `str` | 387 | 37.9% | 386 | 700,909, 229,865 |
| `course_description` | `str` | 402 | 35.5% | 402 | Google Cloud Fundamentals: Core Infra... |
| `Review Count` | `str` | 623 | 0.0% | 351 | 20K, 137K |
| `Difficulty` | `str` | 623 | 0.0% | 4 | Beginner, Intermediate |
| `Type` | `str` | 623 | 0.0% | 5 | Professional Certificate, Specialization |
| `Duration` | `str` | 623 | 0.0% | 4 | 3 - 6 Months, 1 - 3 Months |


### `global_ai_workforce_automation_2015_2025.csv`
- **Dimensions**: 220 rows × 12 columns
- **Memory Usage**: 0.02 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Year` | `int64` | 220 | 0.0% | 11 | Range: [2015 to 2025] |
| `Country` | `str` | 220 | 0.0% | 20 | United States, China |
| `AI_Investment_BillionUSD` | `float64` | 220 | 0.0% | 220 | Range: [5.4 to 177.29] |
| `Automation_Rate_Percent` | `float64` | 220 | 0.0% | 216 | Range: [10.19 to 48.41] |
| `Employment_Rate_Percent` | `float64` | 220 | 0.0% | 213 | Range: [57.12 to 79.95] |
| `Average_Salary_USD` | `float64` | 220 | 0.0% | 220 | Range: [26787.83 to 117335.31] |
| `Productivity_Index` | `float64` | 220 | 0.0% | 215 | Range: [40.4 to 87.26] |
| `Reskilling_Investment_MillionUSD` | `float64` | 220 | 0.0% | 220 | Range: [141.24 to 2371.55] |
| `AI_Policy_Index` | `float64` | 220 | 0.0% | 66 | Range: [0.18 to 1.0] |
| `Job_Displacement_Million` | `float64` | 220 | 0.0% | 78 | Range: [0.02 to 1.01] |
| `Job_Creation_Million` | `float64` | 220 | 0.0% | 152 | Range: [0.03 to 4.95] |
| `AI_Readiness_Score` | `float64` | 220 | 0.0% | 209 | Range: [32.91 to 59.1] |


### `india_job_market_2024_2026.csv`
- **Dimensions**: 5,000 rows × 17 columns
- **Memory Usage**: 1.4 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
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
| `Salary_LPA` | `float64` | 5,000 | 0.0% | 728 | Range: [0.8 to 115.4] |
| `Skills_Required` | `str` | 5,000 | 0.0% | 4,817 | Kotlin, Java, REST APIs, Selenium, Ma... |
| `Education_Required` | `str` | 5,000 | 0.0% | 8 | M.Tech/M.E., B.Tech/B.E. |
| `Openings` | `int64` | 5,000 | 0.0% | 7 | Range: [1 to 20] |
| `Applicants` | `int64` | 5,000 | 0.0% | 989 | Range: [14 to 2387] |
| `Company_Rating` | `float64` | 5,000 | 0.0% | 19 | Range: [2.5 to 4.3] |
| `Date_Posted` | `str` | 5,000 | 0.0% | 697 | 2025-10-31, 2025-05-19 |


### `job_market.csv`
- **Dimensions**: 250 rows × 10 columns
- **Memory Usage**: 0.04 MB
- **Missing Values**: 142 (5.68%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `job_title` | `str` | 250 | 0.0% | 57 | Engineering Manager, Lead Engineer |
| `company` | `str` | 250 | 0.0% | 40 | DataInc, EnterpriseHub |
| `location` | `str` | 250 | 0.0% | 44 | San Francisco, CA, New York, NY |
| `job_type` | `str` | 221 | 11.6% | 11 | Remote, Part-time |
| `category` | `str` | 230 | 8.0% | 12 | Technology, Remote |
| `salary_min` | `int64` | 250 | 0.0% | 206 | Range: [45000 to 156891] |
| `salary_max` | `int64` | 250 | 0.0% | 206 | Range: [70000 to 291345] |
| `experience_required` | `float64` | 207 | 17.2% | 13 | Range: [0.0 to 12.0] |
| `publication_date` | `str` | 250 | 0.0% | 30 | 2025-11-27, 1764193513 |
| `skills` | `str` | 200 | 20.0% | 200 | AWS, Agile, Machine Learning, Kuberne... |


### `job_skills.csv`
- **Dimensions**: 1,250 rows × 7 columns
- **Memory Usage**: 1.84 MB
- **Missing Values**: 43 (0.49%)
- **Duplicate Rows**: 123
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Company` | `str` | 1,250 | 0.0% | 2 | Google, YouTube |
| `Title` | `str` | 1,250 | 0.0% | 794 | Google Cloud Program Manager, Supplie... |
| `Category` | `str` | 1,250 | 0.0% | 23 | Program Management, Manufacturing & S... |
| `Location` | `str` | 1,250 | 0.0% | 92 | Singapore, Shanghai, China |
| `Responsibilities` | `str` | 1,235 | 1.2% | 801 | Shape, shepherd, ship, and show techn... |
| `Minimum Qualifications` | `str` | 1,236 | 1.1% | 807 | BA/BS degree or equivalent practical ... |
| `Preferred Qualifications` | `str` | 1,236 | 1.1% | 821 | Experience in the business technology... |


### `student_placement_salary_elite_v2.csv`
- **Dimensions**: 9,000 rows × 20 columns
- **Memory Usage**: 1.59 MB
- **Missing Values**: 2,596 (1.44%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `student_id` | `str` | 9,000 | 0.0% | 9,000 | S0, S1 |
| `cgpa` | `float64` | 9,000 | 0.0% | 501 | Range: [5.0 to 10.0] |
| `branch` | `str` | 9,000 | 0.0% | 6 | Civil, IT |
| `college_tier` | `int64` | 9,000 | 0.0% | 3 | Range: [1 to 3] |
| `python_skill` | `int64` | 9,000 | 0.0% | 2 | Range: [0 to 1] |
| `dsa_skill` | `int64` | 9,000 | 0.0% | 2 | Range: [0 to 1] |
| `ml_skill` | `int64` | 9,000 | 0.0% | 2 | Range: [0 to 1] |
| `web_dev_skill` | `int64` | 9,000 | 0.0% | 2 | Range: [0 to 1] |
| `coding_score` | `float64` | 9,000 | 0.0% | 1,001 | Range: [0.0 to 100.0] |
| `communication_score` | `float64` | 9,000 | 0.0% | 61 | Range: [4.0 to 10.0] |
| `aptitude_score` | `float64` | 9,000 | 0.0% | 601 | Range: [40.0 to 100.0] |
| `internships` | `int64` | 9,000 | 0.0% | 4 | Range: [0 to 3] |
| `projects` | `int64` | 9,000 | 0.0% | 6 | Range: [1 to 6] |
| `backlogs` | `int64` | 9,000 | 0.0% | 4 | Range: [0 to 3] |
| `resume_score` | `float64` | 9,000 | 0.0% | 893 | Range: [16.5 to 132.1] |
| `skill_score` | `int64` | 9,000 | 0.0% | 5 | Range: [0 to 4] |
| `placed` | `int64` | 9,000 | 0.0% | 2 | Range: [0 to 1] |
| `company_type` | `str` | 7,702 | 14.4% | 4 | MNC, Mid-size |
| `job_role` | `str` | 7,702 | 14.4% | 4 | Software Engineer, Data Scientist |
| `salary_lpa` | `float64` | 9,000 | 0.0% | 4,343 | Range: [0.0 to 129.43] |


### `tech_employment_2000_2025.csv`
- **Dimensions**: 532 rows × 16 columns
- **Memory Usage**: 0.07 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `company` | `str` | 532 | 0.0% | 25 | AMD, Adobe |
| `year` | `int64` | 532 | 0.0% | 25 | Range: [2001 to 2025] |
| `employees_start` | `int64` | 532 | 0.0% | 386 | Range: [8 to 1608000] |
| `employees_end` | `int64` | 532 | 0.0% | 383 | Range: [10 to 1608000] |
| `new_hires` | `int64` | 532 | 0.0% | 461 | Range: [0 to 523940] |
| `layoffs` | `int64` | 532 | 0.0% | 370 | Range: [0 to 96480] |
| `net_change` | `int64` | 532 | 0.0% | 300 | Range: [-67000 to 500000] |
| `hiring_rate_pct` | `float64` | 532 | 0.0% | 315 | Range: [0.0 to 400.0] |
| `attrition_rate_pct` | `float64` | 532 | 0.0% | 45 | Range: [0.0 to 81.2] |
| `revenue_billions_usd` | `float64` | 532 | 0.0% | 453 | Range: [0.0 to 670.0] |
| `stock_price_change_pct` | `float64` | 532 | 0.0% | 407 | Range: [-53.8 to 112.5] |
| `gdp_growth_us_pct` | `float64` | 532 | 0.0% | 18 | Range: [-2.8 to 5.8] |
| `unemployment_rate_us_pct` | `float64` | 532 | 0.0% | 21 | Range: [3.6 to 9.6] |
| `is_estimated` | `bool` | 532 | 0.0% | 2 | Range: [False to True] |
| `confidence_level` | `str` | 532 | 0.0% | 2 | Medium, High |
| `data_quality_score` | `int64` | 532 | 0.0% | 2 | Range: [85 to 95] |


### `tech_hiring_trends_2025_2026.csv`
- **Dimensions**: 21 rows × 15 columns
- **Memory Usage**: 0.0 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Company` | `str` | 21 | 0.0% | 21 | OpenAI, Google |
| `Role` | `str` | 21 | 0.0% | 21 | AI Research Scientist, ML Engineer - ... |
| `Number_Positions` | `int64` | 21 | 0.0% | 19 | Range: [45 to 200] |
| `Date_Posted` | `str` | 21 | 0.0% | 20 | 2026-02-01, 2026-02-08 |
| `Salary_Min` | `int64` | 21 | 0.0% | 13 | Range: [110000 to 180000] |
| `Salary_Max` | `int64` | 21 | 0.0% | 18 | Range: [175000 to 350000] |
| `Location` | `str` | 21 | 0.0% | 13 | San Francisco, CA, Mountain View, CA |
| `Country` | `str` | 21 | 0.0% | 3 | USA, Canada |
| `Remote` | `str` | 21 | 0.0% | 3 | Hybrid, Remote |
| `Skills_Required` | `str` | 21 | 0.0% | 21 | PyTorch, Transformers, NLP, Research,... |
| `Experience_Years` | `int64` | 21 | 0.0% | 7 | Range: [2 to 8] |
| `Department` | `str` | 21 | 0.0% | 10 | Research, AI |
| `Year` | `int64` | 21 | 0.0% | 1 | Range: [2026 to 2026] |
| `Month` | `int64` | 21 | 0.0% | 2 | Range: [1 to 2] |
| `Salary_Average` | `float64` | 21 | 0.0% | 16 | Range: [142500.0 to 265000.0] |


### `tech_layoffs_2025_2026.csv`
- **Dimensions**: 35 rows × 16 columns
- **Memory Usage**: 0.01 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `Company` | `str` | 35 | 0.0% | 35 | Duolingo, Twitch |
| `Employees_Laid_Off` | `int64` | 35 | 0.0% | 32 | Range: [170 to 34000] |
| `Date` | `str` | 35 | 0.0% | 33 | 2025-01-08, 2025-01-09 |
| `Industry` | `str` | 35 | 0.0% | 27 | EdTech, Live Streaming |
| `Location` | `str` | 35 | 0.0% | 21 | Pittsburgh, PA, San Francisco, CA |
| `Country` | `str` | 35 | 0.0% | 5 | USA, Ireland |
| `Reason` | `str` | 35 | 0.0% | 31 | AI replacing content creators, Profit... |
| `Department` | `str` | 35 | 0.0% | 25 | Content, Marketing, Engineering, Mark... |
| `Percentage_Workforce` | `float64` | 35 | 0.0% | 26 | Range: [1.0 to 35.0] |
| `Total_Employees` | `int64` | 35 | 0.0% | 34 | Range: [1000 to 1600000] |
| `Severance_Weeks` | `int64` | 35 | 0.0% | 7 | Range: [4 to 20] |
| `AI_Related` | `str` | 35 | 0.0% | 3 | Yes, No |
| `Year` | `int64` | 35 | 0.0% | 2 | Range: [2025 to 2026] |
| `Month` | `int64` | 35 | 0.0% | 10 | Range: [1 to 12] |
| `Month_Name` | `str` | 35 | 0.0% | 10 | January, February |
| `Quarter` | `int64` | 35 | 0.0% | 4 | Range: [1 to 4] |


### `tech_layoffs_2026_tracker.csv`
- **Dimensions**: 28 rows × 26 columns
- **Memory Usage**: 0.01 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `company` | `str` | 28 | 0.0% | 27 | Amazon, Block |
| `layoff_date` | `str` | 28 | 0.0% | 23 | 2026-01-15, 2026-02-28 |
| `jobs_cut` | `int64` | 28 | 0.0% | 18 | Range: [50 to 30000] |
| `pct_workforce_cut` | `float64` | 28 | 0.0% | 18 | Range: [0.1 to 40.0] |
| `sector` | `str` | 28 | 0.0% | 23 | E-Commerce/Cloud, Fintech |
| `country` | `str` | 28 | 0.0% | 10 | USA, Australia |
| `hq_city` | `str` | 28 | 0.0% | 20 | Seattle, San Francisco |
| `ai_cited` | `bool` | 28 | 0.0% | 2 | Range: [False to True] |
| `reason_stated` | `str` | 28 | 0.0% | 28 | Reduce bureaucracy and management lay... |
| `company_revenue_2025_bn` | `float64` | 28 | 0.0% | 24 | Range: [0.0 to 716.9] |
| `pre_layoff_headcount` | `int64` | 28 | 0.0% | 25 | Range: [2500 to 1550000] |
| `stock_change_day_pct` | `float64` | 28 | 0.0% | 22 | Range: [-2.1 to 5.8] |
| `simultaneous_ai_investment_bn` | `float64` | 28 | 0.0% | 15 | Range: [0.0 to 115.0] |
| `roles_most_affected` | `str` | 28 | 0.0% | 27 | Middle management, program managers, ... |
| `replacement_roles` | `str` | 28 | 0.0% | 18 | AI engineers, data architects, AI pro... |
| `ceo_quote` | `str` | 28 | 0.0% | 28 | Moving faster with fewer layers, Smal... |
| `layoffs_2024` | `int64` | 28 | 0.0% | 9 | Range: [0 to 6000] |
| `layoffs_2025` | `int64` | 28 | 0.0% | 13 | Range: [0 to 14000] |
| `verified_source` | `str` | 28 | 0.0% | 15 | CNBC / NetworkWorld, CNBC / Crunchbase |
| `month` | `str` | 28 | 0.0% | 3 | January 2026, February 2026 |
| `quarter` | `str` | 28 | 0.0% | 1 | Q1 2026 |
| `region` | `str` | 28 | 0.0% | 3 | North America, Asia-Pacific |
| `layoff_size_category` | `str` | 28 | 0.0% | 4 | Mega (5K+), Large (2K-5K) |
| `stock_reaction` | `str` | 28 | 0.0% | 3 | Positive, Negative |
| `laid_off_vs_headcount_pct` | `float64` | 28 | 0.0% | 27 | Range: [0.32 to 40.0] |
| `data_as_of` | `str` | 28 | 0.0% | 1 | March 18, 2026 |


### `tech_layoffs_hiring_trends_elite_v2.csv`
- **Dimensions**: 12,000 rows × 23 columns
- **Memory Usage**: 3.11 MB
- **Missing Values**: 0 (0.0%)
- **Duplicate Rows**: 0
- **Column Schema & Statistics**:

| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |
|---|---|---|---|---|---|
| `record_id` | `str` | 12,000 | 0.0% | 12,000 | T0, T1 |
| `company_name` | `str` | 12,000 | 0.0% | 20 | Microsoft, Palantir |
| `industry` | `str` | 12,000 | 0.0% | 7 | AI, Cybersecurity |
| `country` | `str` | 12,000 | 0.0% | 6 | Singapore, Canada |
| `company_size` | `str` | 12,000 | 0.0% | 4 | Enterprise, Big Tech |
| `month` | `str` | 12,000 | 0.0% | 12 | Mar, Feb |
| `year` | `int64` | 12,000 | 0.0% | 3 | Range: [2024 to 2026] |
| `layoffs_count` | `int64` | 12,000 | 0.0% | 7,081 | Range: [0 to 19999] |
| `layoff_percentage` | `float64` | 12,000 | 0.0% | 401 | Range: [0.0 to 40.0] |
| `reason_for_layoffs` | `str` | 12,000 | 0.0% | 5 | AI Automation, Cost Cutting |
| `ai_automation_impact` | `float64` | 12,000 | 0.0% | 163 | Range: [0.6 to 16.8] |
| `ai_replacement_risk` | `float64` | 12,000 | 0.0% | 91 | Range: [1.0 to 10.0] |
| `open_roles` | `int64` | 12,000 | 0.0% | 5,568 | Range: [52 to 9997] |
| `hiring_trend` | `str` | 12,000 | 0.0% | 4 | Moderate Hiring, Hiring Freeze |
| `remote_jobs_percentage` | `float64` | 12,000 | 0.0% | 801 | Range: [10.0 to 90.0] |
| `top_hiring_role` | `str` | 12,000 | 0.0% | 8 | ML Engineer, Frontend Developer |
| `stock_growth_percent` | `float64` | 12,000 | 0.0% | 1,351 | Range: [-45.0 to 90.0] |
| `revenue_growth_percent` | `float64` | 12,000 | 0.0% | 851 | Range: [-25.0 to 60.0] |
| `salary_budget_change` | `float64` | 12,000 | 0.0% | 600 | Range: [-28.0 to 38.2] |
| `ai_adoption_level` | `float64` | 12,000 | 0.0% | 91 | Range: [1.0 to 10.0] |
| `employee_sentiment` | `float64` | 12,000 | 0.0% | 88 | Range: [1.3 to 10.0] |
| `job_security_score` | `float64` | 12,000 | 0.0% | 91 | Range: [1.0 to 10.0] |
| `market_condition` | `str` | 12,000 | 0.0% | 3 | Bull Market, Recession |

