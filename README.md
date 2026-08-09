# Employment Intelligence & AI Impact Analysis Repository

A comprehensive Data Science, Exploratory Data Analysis (EDA), Bivariate/Multivariate Relationship Mapping, Machine Learning Predictive Modeling, and Workforce Intelligence Framework repository analyzing **22 datasets** (~138,000+ total records), fully aligned with the **Ramdeobaba University Project Synopsis** (*'A Data-Driven Framework for Analyzing Workforce Transformation and Employment Dynamics'*).

---

## Executive Overview & Core Findings

1. **Enterprise AI Adoption vs. Workforce Net Impact**: Across 100,000 enterprise survey records (`ai_company_adoption.csv`), average AI adoption rate is **36.4%**, with a task automation rate of **19.8%**. Total jobs displaced across sample companies = **16.71M**, while total jobs created = **17.68M**, producing a **+976,900 net positive job growth** overall ($\text{NWER} = 1.0585$).
2. **Enterprise AI Archetypes (K-Means Clustering)**: Identified 4 distinct enterprise personas:
   - **AI Expansion Leaders** (15k enterprises, 47.9% adoption, +27 net jobs/firm average)
   - **High-R&D AI Innovators** (33k enterprises, 51.8% adoption)
   - **Conservative Adopters** (60k enterprises, 36.0% adoption)
   - **Efficiency Seekers** (40k enterprises, 20.2% adoption)
3. **Layoff Dynamics & Industry Vulnerability**: Analysis of tech layoffs (2020–2026) indicates layoff events concentrate heavily in **Finance (227 events)**, **Retail (140)**, **Healthcare (123)**, and **Transportation (109)**.
4. **Student Employability & Internship Multiplier**: Student placement analysis (`student_placement_salary_elite_v2.csv`) reveals an **85.58% placement rate**. Completing 2+ internships increases placement probability from **77.0% to 93.0%** (a **1.21x multiplier**).
5. **Machine Learning Predictive Performance**:
   - **Student Employability Classifier**: **89.22% Accuracy** in predicting placement status.
   - **Salary Range Estimator**: $R^2 = 0.6217$ ($\text{RMSE} = 11.00\text{ LPA}$) using Gradient Boosting Regression.
   - **Future Skill/Automation Velocity Predictor**: $R^2 = 0.4716$ using Random Forest Regression.
   - **Emerging Job Role Classifier**: 18.54% top-1 accuracy across 30+ fine-grained role classes.

---

## 🚀 Deployment Files Pre-Configured

All deployment configurations are ready for **Streamlit Cloud**, **Render**, and **GitHub**:
- **Deployment Guide**: [`DEPLOYMENT_GUIDE.md`](file:///d:/Idea%20Lab%20Employment%20Intelligence/DEPLOYMENT_GUIDE.md)
- **Requirements File**: [`requirements.txt`](file:///d:/Idea%20Lab%20Employment%20Intelligence/requirements.txt)
- **Render Service Blueprint**: [`render.yaml`](file:///d:/Idea%20Lab%20Employment%20Intelligence/render.yaml)
- **Procfile**: [`Procfile`](file:///d:/Idea%20Lab%20Employment%20Intelligence/Procfile)
- **Streamlit Styling**: [`.streamlit/config.toml`](file:///d:/Idea%20Lab%20Employment%20Intelligence/.streamlit/config.toml)

---

## Interactive Streamlit Dashboard (`app.py`)

Run the live interactive web dashboard:
```bash
streamlit run app.py
```
*Features 5 interactive pages: Executive Dashboard, 22 Dataset Explorer, Live ML Predictor, Visual Analytics Hub, and Synopsis Alignment.*

---

## Master Repository Documents

- **Deployment Guide**: [`DEPLOYMENT_GUIDE.md`](file:///d:/Idea%20Lab%20Employment%20Intelligence/DEPLOYMENT_GUIDE.md)
- **Master Bundle Folder**: [`Master_Research_Results_and_Visualizations/`](file:///d:/Idea%20Lab%20Employment%20Intelligence/Master_Research_Results_and_Visualizations)
- **Streamlit Web Application**: [`app.py`](file:///d:/Idea%20Lab%20Employment%20Intelligence/app.py)
- **Advanced Processes & Deep Inferences Report**: [`ADVANCED_PROCESSES_INFERENCES.md`](file:///d:/Idea%20Lab%20Employment%20Intelligence/ADVANCED_PROCESSES_INFERENCES.md)
- **Publication Research Paper Document**: [`RESEARCH_PAPER_COMPREHENSIVE_INSIGHTS.md`](file:///d:/Idea%20Lab%20Employment%20Intelligence/RESEARCH_PAPER_COMPREHENSIVE_INSIGHTS.md)
- **Synopsis Research Insights Report**: [`synopsis_research_insights.md`](file:///d:/Idea%20Lab%20Employment%20Intelligence/synopsis_research_insights.md)
- **Dataset Inventory Specification**: [`dataset_inventory.md`](file:///d:/Idea%20Lab%20Employment%20Intelligence/dataset_inventory.md)
- **Initial Data Observations**: [`initial_observations_report.md`](file:///d:/Idea%20Lab%20Employment%20Intelligence/initial_observations_report.md)
- **Project Walkthrough Document**: [`walkthrough.md`](file:///C:/Users/HP/.gemini/antigravity-ide/brain/155e9ed5-20c8-4a50-9b6c-0132e4720b6d/walkthrough.md)
