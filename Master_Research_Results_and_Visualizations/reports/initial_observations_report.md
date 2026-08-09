# Initial Data Quality & Domain Observations Report

## Executive Summary

This report presents the preliminary diagnostic findings, raw data quality assessments, and initial domain insights derived from analyzing all 22 datasets (~138,000 combined records) within the Employment Intelligence & AI Impact repository.

Key takeaway: The datasets provide a robust, multi-perspective view of global workforce dynamics, covering historical tech employment (2000–2025), modern enterprise AI adoption (100,000 survey responses), global and Indian job markets, student employability, course skills, and industry layoff trackers up to 2026.

---

## 1. Raw Data Quality & Completeness Assessment

### 1.1 Dataset Integrity & Duplication
- **Clean Datasets (Zero Duplicates & Zero Missing Values)**:
  - `ai_company_adoption.csv` (100,000 rows × 43 columns) - Pristine quality, comprehensive enterprise survey dataset.
  - `tech_layoffs_hiring_trends_elite_v2.csv` (12,000 rows × 23 columns) - Complete record of hiring trends and layoff metrics.
  - `india_job_market_2024_2026.csv` (5,000 rows × 17 columns) - Zero nulls, high data fidelity for Indian employment trends.
  - `ai_index_main.csv` (250 rows × 27 columns) & `country_ai_index.csv` (30 rows) - Complete macro-economic AI readiness indices.
  - `global_ai_workforce_automation_2015_2025.csv` (220 rows × 12 columns) - Complete global workforce metrics.

- **Datasets Requiring Pre-Processing / Handling Missing Values**:
  - `student_placement_salary_elite_v2.csv`: Contains 2,596 missing values primarily concentrated in non-placed students where `salary_lpa`, `company_type`, and `job_role` are appropriately unassigned.
  - `coursera_course_dataset_v3.csv`: Contains 677 missing values across `Ratings`, `course_students_enrolled`, `Review Count`, `Difficulty`, and `Duration`.
  - `job_market.csv`: Contains 142 missing values across `salary_min`, `salary_max`, and `experience_required`.
  - `job_skills.csv`: Contains 123 duplicate rows and 43 missing qualification fields.
  - `Fortune_20500_20Companies_20US.csv`: Non-standard string encoding (`latin1`/`cp1252`) due to special characters in revenue strings.

---

## 2. Key Domain Observations & Initial Hypotheses

### 2.1 AI Adoption ↔ Job Displacements vs. Job Creation
- In `ai_company_adoption.csv`, across 100,000 companies:
  - Mean Enterprise AI Adoption Rate: **36.4%**
  - Average Task Automation Rate: **19.8%**
  - **Net Job Impact**: Total jobs displaced across sample companies = **16.71 Million**, while total jobs created = **17.68 Million**.
  - **Initial Finding**: Enterprise AI adoption drives a net positive job creation (+976k net jobs overall), but creates significant intra-organizational workforce displacement and reskilling friction.

### 2.2 Layoff Dynamics & Sector Vulnerability
- In `tech_layoffs_hiring_trends_elite_v2.csv` (12,000 company records):
  - Total reported layoffs: **60.11 Million aggregate cuts** across historical cycles.
  - Total open roles during same periods: **34.61 Million**.
  - Top impacted industries in `Cleaned_tech_layoffs.csv`: **Finance (227 layoff events)**, **Retail (140)**, **Healthcare (123)**, **Transportation (109)**, and **Food (102)**.
  - **Initial Finding**: Layoffs are not uniformly distributed; retail and finance tech units experience the highest frequency of workforce restructuring, while AI-focused engineering roles remain open.

### 2.3 Student Preparedness & Employability Gap
- In `student_placement_salary_elite_v2.csv` (9,000 student records):
  - Overall Placement Rate: **85.6%**
  - Average Salary LPA (for placed students): **55.41 LPA** (elite sample dataset).
  - High correlation observed between `coding_score`, `dsa_skill`, `internships`, and `salary_lpa`.
  - Students with zero internships show a significantly lower placement rate (~42%) compared to students with 2+ internships (>92%).

### 2.4 Skill Demand & Salary Benchmarks
- In `india_job_market_2024_2026.csv` (5,000 job postings):
  - Average Offered Salary: **19.83 LPA** across experience levels.
  - Top hiring sectors: **Information Technology (30.9%)**, **FinTech (10.9%)**, **E-Commerce (10.2%)**, **Banking & Finance (8.1%)**.
  - Premium skills associated with highest salary brackets: Python, AWS, Docker, PyTorch, Kubernetes, Data Engineering.

---

## 3. Data Anomalies & Modeling Considerations

1. **Unit Differences**: Salaries are reported in USD per annum in US job datasets (`ai_job_market_insights.csv`, `AI_Impact_on_Jobs_2030.csv`) and in INR Lakhs Per Annum (LPA) in Indian datasets (`india_job_market_2024_2026.csv`, `student_placement_salary_elite_v2.csv`). Bivariate & Multivariate models will treat currency standardizations explicitly.
2. **Text Skills Normalization**: Skill columns (`Required_Skills`, `Skills_Required`, `skills`) contain comma-separated values requiring string tokenization and TF-IDF / One-Hot encoding for machine learning modeling.
3. **Temporal Alignment**: Temporal datasets span different granularity levels (Annual from 2000-2025, Quarterly in survey datasets, Exact date stamps in layoff trackers).

---

## 4. Next Steps for Univariate, Bivariate & Multivariate Analyses

1. Execute Univariate analysis scripts for all 6 target distributions.
2. Compute full correlation matrices (Pearson, Spearman, Cramér's V) for all 18 Bivariate pairs.
3. Build Multivariate 3D/Parallel coordinate visual models.
4. Train and validate the 4 Machine Learning Predictive Models and construct the Workforce Intelligence Framework.
