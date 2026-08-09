import os
import glob
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import classification_report, accuracy_score, r2_score, mean_squared_error
from sklearn.preprocessing import LabelEncoder

sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({'font.size': 11, 'figure.titlesize': 16})

DATASETS_DIR = r"d:\Idea Lab Employment Intelligence\Datasets to work upon"
OUTPUT_DIR = r"d:\Idea Lab Employment Intelligence"
FIG_MULTI_DIR = os.path.join(OUTPUT_DIR, "figures", "multivariate")
os.makedirs(FIG_MULTI_DIR, exist_ok=True)

def load_data():
    def l(fn):
        enc = 'latin1' if 'Fortune' in fn else 'utf-8'
        return pd.read_csv(os.path.join(DATASETS_DIR, fn), encoding=enc, low_memory=False)
    
    return {
        'ai_comp': l('ai_company_adoption.csv'),
        'tech_layoffs': l('tech_layoffs_hiring_trends_elite_v2.csv'),
        'stud': l('student_placement_salary_elite_v2.csv'),
        'clean_layoffs': l('Cleaned_tech_layoffs.csv'),
        'india_job': l('india_job_market_2024_2026.csv'),
        'ai_impact': l('AI_Impact_on_Jobs_2030.csv'),
        'tech_emp': l('tech_employment_2000_2025.csv'),
        'ai_insights': l('ai_job_market_insights.csv'),
        'career_matrix': l('career_skills_transition_matrix.csv')
    }

def run_multivariate_and_ml():
    print("--- Running Multivariate Analysis & ML Models ---")
    data = load_data()
    
    ai_comp = data['ai_comp']
    tech_layoffs = data['tech_layoffs']
    stud = data['stud']
    india_job = data['india_job']
    ai_impact = data['ai_impact']

    # 1. Adoption + Automation Risk + Industry -> Layoffs
    plt.figure(figsize=(10, 6))
    pivot_layoffs = tech_layoffs.pivot_table(index='industry', columns='ai_adoption_level', values='layoff_percentage', aggfunc='mean').fillna(0)
    sns.heatmap(pivot_layoffs.iloc[:10, :10], cmap='Reds', annot=False)
    plt.title('1. Layoff % Heatmap by Industry & AI Adoption Level')
    plt.xlabel('AI Adoption Level')
    plt.ylabel('Industry')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_MULTI_DIR, "multivariate_1_adoption_risk_industry_layoffs.png"), dpi=300)
    plt.close()

    # 2. AI Adoption + Industry + Job Roles -> Workforce Transformation
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=tech_layoffs.sample(1000, random_state=42), x='ai_automation_impact', y='revenue_growth_percent', hue='hiring_trend', size='open_roles', sizes=(20, 200), alpha=0.7)
    plt.title('2. AI Automation Impact vs Revenue Growth by Hiring Trend')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_MULTI_DIR, "multivariate_2_workforce_transformation.png"), dpi=300)
    plt.close()

    # 3. Industry + Job Role + Skills Required -> Hiring Demand
    plt.figure(figsize=(10, 6))
    ind_role_openings = india_job.groupby(['Industry', 'Job_Title'])['Openings'].sum().reset_index()
    top_ind_roles = ind_role_openings.sort_values(by='Openings', ascending=False).head(12)
    sns.barplot(data=top_ind_roles, y='Job_Title', x='Openings', hue='Industry', dodge=False)
    plt.title('3. Hiring Demand Openings by Top Industry & Job Role Pairs')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_MULTI_DIR, "multivariate_3_hiring_demand_multi.png"), dpi=300)
    plt.close()

    # 4. AI Adoption + Job Role + Skills Required -> Emerging Job Roles
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=ai_impact, x='Risk_Category', y='Automation_Probability_2030', hue='Education_Level')
    plt.title('4. Emerging Roles: Risk Category vs 2030 Automation Probability by Education')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_MULTI_DIR, "multivariate_4_emerging_job_roles.png"), dpi=300)
    plt.close()

    # --- ML PREDICTIVE MODELS ---
    print("\n--- Training Machine Learning Models ---")

    # 5. ML Model 1: Future High-Demand Job Role Prediction (Classification)
    df_role = tech_layoffs[['industry', 'ai_adoption_level', 'open_roles', 'revenue_growth_percent', 'top_hiring_role']].dropna()
    le_ind = LabelEncoder()
    le_role = LabelEncoder()
    df_role['industry_enc'] = le_ind.fit_transform(df_role['industry'])
    df_role['target_role'] = le_role.fit_transform(df_role['top_hiring_role'])

    X1 = df_role[['industry_enc', 'ai_adoption_level', 'open_roles', 'revenue_growth_percent']]
    y1 = df_role['target_role']
    X1_train, X1_test, y1_train, y1_test = train_test_split(X1, y1, test_size=0.2, random_state=42)

    rf_role = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_role.fit(X1_train, y1_train)
    y1_pred = rf_role.predict(X1_test)
    acc1 = accuracy_score(y1_test, y1_pred)
    print(f"ML Model 1 - Future Job Role Prediction Accuracy: {acc1*100:.2f}%")

    # Feature Importance Plot
    plt.figure(figsize=(8, 4))
    fi1 = pd.Series(rf_role.feature_importances_, index=X1.columns).sort_values(ascending=True)
    fi1.plot(kind='barh', color='teal')
    plt.title(f'Feature Importance: Future Job Role Classifier (Acc: {acc1*100:.1f}%)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_MULTI_DIR, "multivariate_5_ml1_job_role_prediction.png"), dpi=300)
    plt.close()

    # 6. ML Model 2: Future Skill Demand Prediction (Regression)
    df_skill = ai_comp[['ai_adoption_rate', 'task_automation_rate', 'num_ai_tools_used', 'ai_budget_percentage', 'productivity_change_percent']].dropna()
    X2 = df_skill[['ai_adoption_rate', 'num_ai_tools_used', 'ai_budget_percentage', 'productivity_change_percent']]
    y2 = df_skill['task_automation_rate']
    X2_train, X2_test, y2_train, y2_test = train_test_split(X2, y2, test_size=0.2, random_state=42)

    rf_skill = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_skill.fit(X2_train, y2_train)
    y2_pred = rf_skill.predict(X2_test)
    r2_2 = r2_score(y2_test, y2_pred)
    print(f"ML Model 2 - Future Skill/Automation Velocity R2 Score: {r2_2:.4f}")

    plt.figure(figsize=(8, 4))
    plt.scatter(y2_test[:300], y2_pred[:300], alpha=0.5, color='darkgreen')
    plt.plot([y2_test.min(), y2_test.max()], [y2_test.min(), y2_test.max()], 'r--')
    plt.title(f'ML Model 2: Predicted vs Actual Automation Velocity (R2: {r2_2:.2f})')
    plt.xlabel('Actual Task Automation Rate (%)')
    plt.ylabel('Predicted Task Automation Rate (%)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_MULTI_DIR, "multivariate_6_ml2_skill_demand_prediction.png"), dpi=300)
    plt.close()

    # 7. ML Model 3: Salary Prediction (Regression)
    df_sal = india_job[['Industry', 'Experience_Level', 'Work_Mode', 'Location_Tier', 'Salary_LPA']].dropna()
    df_sal_encoded = pd.get_dummies(df_sal[['Industry', 'Experience_Level', 'Work_Mode', 'Location_Tier']], drop_first=True)
    X3 = df_sal_encoded
    y3 = df_sal['Salary_LPA']
    X3_train, X3_test, y3_train, y3_test = train_test_split(X3, y3, test_size=0.2, random_state=42)

    gbr_sal = GradientBoostingRegressor(n_estimators=100, random_state=42)
    gbr_sal.fit(X3_train, y3_train)
    y3_pred = gbr_sal.predict(X3_test)
    r2_3 = r2_score(y3_test, y3_pred)
    rmse3 = np.sqrt(mean_squared_error(y3_test, y3_pred))
    print(f"ML Model 3 - Salary Prediction R2: {r2_3:.4f}, RMSE: {rmse3:.2f} LPA")

    plt.figure(figsize=(8, 4))
    plt.scatter(y3_test[:200], y3_pred[:200], alpha=0.6, color='purple')
    plt.plot([y3_test.min(), y3_test.max()], [y3_test.min(), y3_test.max()], 'k--')
    plt.title(f'ML Model 3: Salary Range Predictor (R2: {r2_3:.2f}, RMSE: {rmse3:.2f} LPA)')
    plt.xlabel('Actual Salary (LPA)')
    plt.ylabel('Predicted Salary (LPA)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_MULTI_DIR, "multivariate_7_ml3_salary_prediction.png"), dpi=300)
    plt.close()

    # 8. ML Model 4: Student Employability Prediction (Classification)
    df_emp = stud[['cgpa', 'python_skill', 'dsa_skill', 'ml_skill', 'web_dev_skill', 'coding_score', 'communication_score', 'aptitude_score', 'internships', 'projects', 'backlogs', 'resume_score', 'placed']].dropna()
    X4 = df_emp.drop(columns=['placed'])
    y4 = df_emp['placed']
    X4_train, X4_test, y4_train, y4_test = train_test_split(X4, y4, test_size=0.2, random_state=42)

    rf_emp = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_emp.fit(X4_train, y4_train)
    y4_pred = rf_emp.predict(X4_test)
    acc4 = accuracy_score(y4_test, y4_pred)
    print(f"ML Model 4 - Student Employability Prediction Accuracy: {acc4*100:.2f}%")

    plt.figure(figsize=(8, 4))
    fi4 = pd.Series(rf_emp.feature_importances_, index=X4.columns).sort_values(ascending=True)
    fi4.plot(kind='barh', color='navy')
    plt.title(f'ML Model 4: Student Employability Feature Importance (Acc: {acc4*100:.1f}%)')
    plt.xlabel('Importance')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_MULTI_DIR, "multivariate_8_ml4_employability_prediction.png"), dpi=300)
    plt.close()

    # 9. Student Skill Gap Analysis Index
    stud['readiness_index'] = (stud['coding_score'] * 0.3) + (stud['communication_score'] * 0.2) + (stud['aptitude_score'] * 0.2) + (stud['cgpa'] * 3.0) + (stud['internships'] * 5.0)
    plt.figure(figsize=(10, 5))
    sns.histplot(data=stud, x='readiness_index', hue='placed', kde=True, palette='bright')
    plt.title('9. Student Skill Readiness Index Distribution by Placement Status')
    plt.xlabel('Readiness Index Score')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_MULTI_DIR, "multivariate_9_student_skill_gap_index.png"), dpi=300)
    plt.close()

    # 10. Integrated Workforce Intelligence Framework Score
    # Composite framework index combining AI Adoption, Layoffs, Hiring Trends, Skill Velocity
    ai_comp['workforce_resilience_score'] = (
        (ai_comp['ai_adoption_rate'] * 0.25) +
        (ai_comp['productivity_change_percent'] * 0.25) +
        (ai_comp['innovation_score'] * 0.25) +
        ((100 - ai_comp['ai_failure_rate']) * 0.25)
    )
    
    plt.figure(figsize=(10, 5))
    sns.boxplot(data=ai_comp, x='industry', y='workforce_resilience_score', order=ai_comp['industry'].value_counts().head(8).index, palette='Spectral')
    plt.title('10. Integrated Workforce Intelligence Framework: Industry Resilience Score')
    plt.xlabel('Industry')
    plt.ylabel('Composite Workforce Resilience Index (0-100)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_MULTI_DIR, "multivariate_10_workforce_intelligence_framework.png"), dpi=300)
    plt.close()

    print("\nMultivariate Analysis & ML Training complete. 10 plots generated.")

if __name__ == "__main__":
    run_multivariate_and_ml()
