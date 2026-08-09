import os
import glob
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 13,
    'axes.titlesize': 15,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.titlesize': 17
})

DATASETS_DIR = r"d:\Idea Lab Employment Intelligence\Datasets to work upon"
OUTPUT_DIR = r"d:\Idea Lab Employment Intelligence"
FIG_UNI_DIR = os.path.join(OUTPUT_DIR, "figures", "univariate")
FIG_BI_DIR = os.path.join(OUTPUT_DIR, "figures", "bivariate")

os.makedirs(FIG_UNI_DIR, exist_ok=True)
os.makedirs(FIG_BI_DIR, exist_ok=True)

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
        'job_market': l('job_market.csv'),
        'job_skills': l('job_skills.csv'),
        'coursera': l('coursera_course_dataset_v3.csv'),
        'career_matrix': l('career_skills_transition_matrix.csv'),
        'global_auto': l('global_ai_workforce_automation_2015_2025.csv')
    }

def run_univariate(data):
    print("--- Running Univariate Analysis ---")
    
    # 1. Layoff Distribution
    plt.figure(figsize=(14, 6))
    clean_layoffs = data['clean_layoffs']
    yearly_layoffs = clean_layoffs.groupby('Year')['Laid_Off'].sum().reset_index()
    yearly_layoffs = yearly_layoffs[yearly_layoffs['Year'] >= 2020]
    
    plt.subplot(1, 2, 1)
    sns.barplot(data=yearly_layoffs, x='Year', y='Laid_Off', color='crimson')
    plt.title('Layoffs Distribution Across Years (2020-2024)')
    plt.xlabel('Year')
    plt.ylabel('Total Laid Off')
    
    plt.subplot(1, 2, 2)
    top_ind = clean_layoffs.groupby('Industry')['Laid_Off'].sum().nlargest(8).reset_index()
    sns.barplot(data=top_ind, y='Industry', x='Laid_Off', color='purple')
    plt.title('Top 8 Industries by Total Layoffs')
    plt.xlabel('Total Laid Off')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_UNI_DIR, "1_layoff_distribution.png"), dpi=300)
    plt.close()

    # 2. AI Adoption Distribution
    plt.figure(figsize=(12, 5))
    ai_comp = data['ai_comp']
    plt.subplot(1, 2, 1)
    sns.histplot(ai_comp['ai_adoption_rate'], kde=True, color='teal', bins=30)
    plt.title('AI Adoption Rate Distribution (%)')
    plt.xlabel('AI Adoption Rate (%)')
    
    plt.subplot(1, 2, 2)
    stage_counts = ai_comp['ai_adoption_stage'].value_counts()
    plt.pie(stage_counts, labels=stage_counts.index, autopct='%1.1f%%', colors=sns.color_palette('pastel'))
    plt.title('AI Adoption Stages Across Enterprises')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_UNI_DIR, "2_ai_adoption_distribution.png"), dpi=300)
    plt.close()

    # 3. Skill Demand Distribution
    plt.figure(figsize=(10, 6))
    india_job = data['india_job']
    skills_list = []
    for s in india_job['Skills_Required'].dropna():
        skills_list.extend([x.strip() for x in str(s).split(',')])
    
    top_skills = pd.DataFrame(Counter(skills_list).most_common(12), columns=['Skill', 'Frequency'])
    sns.barplot(data=top_skills, y='Skill', x='Frequency', color='seagreen')
    plt.title('Top 12 Most Demanded Skills in Job Postings')
    plt.xlabel('Job Posting Count')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_UNI_DIR, "3_skill_demand_distribution.png"), dpi=300)
    plt.close()

    # 4. Salary Distribution
    plt.figure(figsize=(12, 5))
    plt.subplot(1, 2, 1)
    sns.histplot(india_job['Salary_LPA'], kde=True, color='forestgreen', bins=25)
    plt.title('Salary Distribution in India Job Market (LPA)')
    plt.xlabel('Salary (LPA)')
    
    plt.subplot(1, 2, 2)
    ai_impact = data['ai_impact']
    sns.boxplot(y=ai_impact['Average_Salary'], color='skyblue')
    plt.title('Global AI Job Salary Distribution ($)')
    plt.ylabel('Salary (USD)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_UNI_DIR, "4_salary_distribution.png"), dpi=300)
    plt.close()

    # 5. Experience Distribution
    plt.figure(figsize=(10, 5))
    exp_order = ['Fresher (0-1 yr)', 'Junior (1-3 yrs)', 'Mid (3-6 yrs)', 'Senior (6-10 yrs)', 'Lead (10+ yrs)']
    sns.countplot(data=india_job, x='Experience_Level', order=exp_order, color='darkmagenta')
    plt.title('Required Experience Level Distribution')
    plt.xlabel('Experience Level')
    plt.ylabel('Posting Count')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_UNI_DIR, "5_experience_distribution.png"), dpi=300)
    plt.close()

    # 6. Student Preparedness Distribution
    plt.figure(figsize=(14, 5))
    stud = data['stud']
    plt.subplot(1, 3, 1)
    sns.histplot(stud['cgpa'], kde=True, color='dodgerblue')
    plt.title('Student CGPA Distribution')
    
    plt.subplot(1, 3, 2)
    sns.histplot(stud['coding_score'], kde=True, color='darkorange')
    plt.title('Coding Score Distribution')
    
    plt.subplot(1, 3, 3)
    sns.countplot(data=stud, x='internships', color='darkcyan')
    plt.title('Internship Count Distribution')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_UNI_DIR, "6_student_preparedness_distribution.png"), dpi=300)
    plt.close()
    
    print("Univariate Analysis complete. 6 plots generated.")

def run_bivariate(data):
    print("--- Running Bivariate Analysis (18 Pairs) ---")
    ai_comp = data['ai_comp']
    tech_layoffs = data['tech_layoffs']
    stud = data['stud']
    clean_layoffs = data['clean_layoffs']
    india_job = data['india_job']
    ai_impact = data['ai_impact']
    ai_insights = data['ai_insights']
    career_matrix = data['career_matrix']

    # 1. AI Adoption ↔ Layoffs
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=tech_layoffs, x='ai_adoption_level', y='layoff_percentage', alpha=0.5, color='crimson')
    sns.regplot(data=tech_layoffs, x='ai_adoption_level', y='layoff_percentage', scatter=False, color='black')
    plt.title('1. AI Adoption Level vs. Layoff Percentage')
    plt.xlabel('AI Adoption Level')
    plt.ylabel('Layoff Percentage (%)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_1_ai_adoption_vs_layoffs.png"), dpi=300)
    plt.close()

    # 2. AI Adoption ↔ Workforce Transformation
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=ai_comp.sample(2000, random_state=42), x='jobs_displaced', y='jobs_created', hue='ai_adoption_stage', alpha=0.7)
    plt.title('2. Jobs Displaced vs. Jobs Created by AI Adoption Stage')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_2_workforce_transformation.png"), dpi=300)
    plt.close()

    # 3. AI Adoption ↔ Emerging Job Roles
    plt.figure(figsize=(10, 5))
    top_roles = tech_layoffs.groupby('top_hiring_role')['ai_adoption_level'].mean().nlargest(10).reset_index()
    sns.barplot(data=top_roles, y='top_hiring_role', x='ai_adoption_level', color='teal')
    plt.title('3. Mean AI Adoption Level Across Emerging Hiring Roles')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_3_emerging_job_roles.png"), dpi=300)
    plt.close()

    # 4. AI Adoption ↔ Skill Demand
    plt.figure(figsize=(10, 5))
    sns.boxplot(data=ai_insights, x='AI_Adoption_Level', y='Salary_USD', color='lightblue')
    plt.title('4. AI Adoption Level vs. Salary Range in AI Job Market Insights')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_4_ai_adoption_vs_skill_demand.png"), dpi=300)
    plt.close()

    # 5. Automation Risk ↔ Occupation
    plt.figure(figsize=(10, 6))
    top_risk = ai_impact.groupby('Job_Title')['Automation_Probability_2030'].mean().nlargest(10).reset_index()
    sns.barplot(data=top_risk, y='Job_Title', x='Automation_Probability_2030', color='darkorange')
    plt.title('5. Top 10 Occupations by 2030 Automation Risk Probability')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_5_automation_risk_vs_occupation.png"), dpi=300)
    plt.close()

    # 6. Layoffs ↔ Industry
    plt.figure(figsize=(10, 5))
    ind_layoff = tech_layoffs.groupby('industry')['layoffs_count'].sum().nlargest(10).reset_index()
    sns.barplot(data=ind_layoff, y='industry', x='layoffs_count', color='steelblue')
    plt.title('6. Total Layoffs Count Across Top 10 Industries')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_6_layoffs_vs_industry.png"), dpi=300)
    plt.close()

    # 7. Layoffs ↔ Job Roles / Departments
    plt.figure(figsize=(10, 5))
    dept_layoffs = clean_layoffs.groupby('Stage')['Laid_Off'].sum().nlargest(8).reset_index()
    sns.barplot(data=dept_layoffs, y='Stage', x='Laid_Off', color='firebrick')
    plt.title('7. Total Layoffs by Company Funding Stage / Department')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_7_layoffs_vs_stage_department.png"), dpi=300)
    plt.close()

    # 8. Hiring Demand ↔ Skills Required
    plt.figure(figsize=(10, 5))
    sns.boxplot(data=india_job, x='Work_Mode', y='Openings', color='lightgreen')
    plt.title('8. Open Hiring Positions Across Work Modes')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_8_hiring_demand_vs_skills.png"), dpi=300)
    plt.close()

    # 9. Hiring Demand ↔ Job Roles
    plt.figure(figsize=(10, 5))
    role_demand = india_job.groupby('Job_Title')['Openings'].sum().nlargest(10).reset_index()
    sns.barplot(data=role_demand, y='Job_Title', x='Openings', color='royalblue')
    plt.title('9. Highest Hiring Demand Job Roles (Total Openings)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_9_hiring_demand_vs_job_roles.png"), dpi=300)
    plt.close()

    # 10. Industry ↔ Skill Demand
    plt.figure(figsize=(10, 6))
    ind_skills = india_job.groupby(['Industry', 'Experience_Level']).size().unstack(fill_value=0)
    sns.heatmap(ind_skills.head(10), annot=True, fmt='d', cmap='YlGnBu')
    plt.title('10. Industry vs. Experience Level Demand Heatmap')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_10_industry_vs_skill_demand.png"), dpi=300)
    plt.close()

    # 11. Job Roles ↔ Required Skills
    plt.figure(figsize=(10, 5))
    sns.countplot(data=india_job, y='Job_Title', hue='Job_Type', order=india_job['Job_Title'].value_counts().head(6).index)
    plt.title('11. Top Job Roles by Employment Type')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_11_job_roles_vs_type.png"), dpi=300)
    plt.close()

    # 12. Experience Level ↔ Skill Requirements (Salary impact)
    plt.figure(figsize=(8, 5))
    exp_order = ['Fresher (0-1 yr)', 'Junior (1-3 yrs)', 'Mid (3-6 yrs)', 'Senior (6-10 yrs)', 'Lead (10+ yrs)']
    sns.boxplot(data=india_job, x='Experience_Level', y='Salary_LPA', order=exp_order, color='plum')
    plt.title('12. Experience Level vs. Salary Range (LPA)')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_12_experience_vs_salary.png"), dpi=300)
    plt.close()

    # 13. Job Roles ↔ Salary
    plt.figure(figsize=(10, 6))
    top_role_sal = india_job.groupby('Job_Title')['Salary_LPA'].mean().nlargest(10).reset_index()
    sns.barplot(data=top_role_sal, y='Job_Title', x='Salary_LPA', color='mediumseagreen')
    plt.title('13. Average Salary (LPA) by Job Title')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_13_job_roles_vs_salary.png"), dpi=300)
    plt.close()

    # 14. Skills ↔ Salary
    plt.figure(figsize=(10, 5))
    stud_skills = stud.groupby('branch')['salary_lpa'].mean().reset_index()
    sns.barplot(data=stud_skills, x='branch', y='salary_lpa', color='coral')
    plt.title('14. Academic Skill Branch vs. Offered Salary LPA')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_14_skills_vs_salary.png"), dpi=300)
    plt.close()

    # 15. Role Transition ↔ Skill Gap
    plt.figure(figsize=(10, 5))
    sns.barplot(data=career_matrix, y='Old_Role', x='Reskilling_Time_Months', color='slateblue')
    plt.title('15. Role Transition vs. Reskilling Duration (Months)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_15_role_transition_vs_reskilling.png"), dpi=300)
    plt.close()

    # 16. Reskilling Time ↔ Transition Success
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=career_matrix, x='Reskilling_Time_Months', y='Success_Rate', s=100, color='darkgreen')
    sns.regplot(data=career_matrix, x='Reskilling_Time_Months', y='Success_Rate', scatter=False, color='gray')
    plt.title('16. Reskilling Time vs. Transition Success Rate (%)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_16_reskilling_time_vs_success.png"), dpi=300)
    plt.close()

    # 17. Student Skills ↔ Industry Skill Demand
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=stud, x='coding_score', y='salary_lpa', hue='placed', alpha=0.6, palette='coolwarm')
    plt.title('17. Student Coding Score vs. Offered Salary (Placed vs Non-Placed)')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_17_student_skills_vs_salary.png"), dpi=300)
    plt.close()

    # 18. Student Awareness ↔ Career Preparedness
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=stud, x='internships', y='skill_score', color='goldenrod')
    plt.title('18. Number of Internships Completed vs. Skill Score Index')
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_BI_DIR, "bivariate_18_student_awareness_preparedness.png"), dpi=300)
    plt.close()

    print("Bivariate Analysis complete. 18 plots generated.")

if __name__ == "__main__":
    data = load_data()
    run_univariate(data)
    run_bivariate(data)
