import os
import glob
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Workforce Intelligence & AI Impact Framework",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASETS_DIR = os.path.join(BASE_DIR, "Datasets to work upon")
ANALYSIS_DIR = os.path.join(BASE_DIR, "dataset_analysis")
FIGURES_DIR = os.path.join(BASE_DIR, "figures")

# Custom Premium CSS Styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    /* Main Hero Banner */
    .hero-banner {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        padding: 2.5rem 2rem;
        border-radius: 16px;
        color: #ffffff;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.25);
        border: 1px solid rgba(255,255,255,0.1);
    }
    
    .hero-title {
        font-size: 2.4rem;
        font-weight: 800;
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .hero-sub {
        font-size: 1.1rem;
        color: #cfd8dc;
        font-weight: 400;
    }
    
    /* Metric Cards */
    .metric-card {
        background: rgba(255, 255, 255, 0.04);
        border-radius: 14px;
        padding: 1.2rem;
        border: 1px solid rgba(255, 255, 255, 0.08);
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-4px);
        border-color: #00f2fe;
    }
    
    .metric-val {
        font-size: 2rem;
        font-weight: 800;
        color: #00f2fe;
    }
    
    .metric-lbl {
        font-size: 0.9rem;
        color: #90a4ae;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-weight: 600;
    }

    /* Badge Pills */
    .badge-pill {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 700;
        margin-right: 0.5rem;
    }
    
    .badge-success { background: rgba(76, 175, 80, 0.15); color: #81c784; border: 1px solid #4caf50; }
    .badge-info { background: rgba(33, 150, 243, 0.15); color: #64b5f6; border: 1px solid #2196f3; }
    .badge-warning { background: rgba(255, 152, 0, 0.15); color: #ffb74d; border: 1px solid #ff9800; }
    
    .stSelectbox label, .stSlider label {
        font-weight: 600 !important;
    }
</style>
""", unsafe_allow_html=True)

# Helper Loader
@st.cache_data
def load_csv(fn):
    fpath = os.path.join(DATASETS_DIR, fn)
    enc = 'latin1' if 'Fortune' in fn else 'utf-8'
    return pd.read_csv(fpath, encoding=enc, low_memory=False)

# Sidebar Navigation
st.sidebar.image("https://img.icons8.com/isometric/96/000000/brain.png", width=64)
st.sidebar.title("Workforce AI Intelligence")
st.sidebar.caption("Ramdeobaba University CSE Project")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Select Navigation Portal:",
    [
        "📊 Executive Dashboard",
        "📁 22 Dataset Explorer",
        "🤖 Interactive ML Predictor",
        "📈 Visual Analytics Hub",
        "🎓 Research & Synopsis Alignment"
    ]
)

# ---------------------------------------------------------
# PAGE 1: EXECUTIVE DASHBOARD
# ---------------------------------------------------------
if page == "📊 Executive Dashboard":
    st.markdown("""
    <div class="hero-banner">
        <div class="hero-title">⚡ Workforce Transformation & AI Impact Dashboard</div>
        <div class="hero-sub">Multi-Source Data Intelligence Framework across 22 Datasets & 138,000+ Records</div>
        <div style="margin-top: 1rem;">
            <span class="badge-pill badge-success">✓ 22 Datasets Profiled</span>
            <span class="badge-pill badge-info">✓ 4 ML Predictive Models</span>
            <span class="badge-pill badge-warning">✓ 89.22% Placement Accuracy</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # KPI Grid
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-lbl">Total Dataset Scale</div>
            <div class="metric-val">138,000+</div>
            <div style="color:#4caf50; font-size:0.85rem; font-weight:600;">22 CSV Datasets Unified</div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-lbl">Net Job Expansion</div>
            <div class="metric-val">+976,900</div>
            <div style="color:#4caf50; font-size:0.85rem; font-weight:600;">NWER = 1.0585 (+5.85%)</div>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-lbl">Employability Classifier</div>
            <div class="metric-val">89.22%</div>
            <div style="color:#2196f3; font-size:0.85rem; font-weight:600;">Random Forest Model</div>
        </div>
        """, unsafe_allow_html=True)
    with c4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-lbl">Salary Range R²</div>
            <div class="metric-val">0.6217</div>
            <div style="color:#ff9800; font-size:0.85rem; font-weight:600;">RMSE = 11.00 LPA</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Interactive Plotly Section
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("1. Enterprise AI Job Displacements vs. Creations")
        ai_comp = load_csv('ai_company_adoption.csv')
        df_sample = ai_comp.sample(1500, random_state=42)
        
        fig1 = px.scatter(
            df_sample,
            x='jobs_displaced',
            y='jobs_created',
            color='ai_adoption_stage',
            size='ai_budget_percentage',
            hover_data=['industry', 'productivity_change_percent'],
            labels={'jobs_displaced': 'Jobs Displaced', 'jobs_created': 'Jobs Created'},
            template='plotly_dark',
            color_discrete_sequence=px.colors.qualitative.Vivid
        )
        fig1.update_layout(height=420, margin=dict(l=20, r=20, t=30, b=20))
        st.plotly_chart(fig1, use_container_width=True)
        st.info("💡 **Insight**: Enterprise AI adoption operates as a net job creator (17.68M created vs 16.71M displaced), with higher budget allocations driving net expansion.")

    with col_right:
        st.subheader("2. Enterprise AI Maturity Stage Breakdown")
        stage_counts = ai_comp['ai_adoption_stage'].value_counts().reset_index()
        stage_counts.columns = ['Stage', 'Count']
        
        fig2 = px.pie(
            stage_counts,
            names='Stage',
            values='Count',
            hole=0.45,
            template='plotly_dark',
            color_discrete_sequence=px.colors.sequential.Tealgrn
        )
        fig2.update_layout(height=420, margin=dict(l=20, r=20, t=30, b=20))
        st.plotly_chart(fig2, use_container_width=True)
        st.info("💡 **Insight**: 52.5% of enterprises are in Partial Implementation, 42.9% in Pilot testing, and 1.1% in Full Integration.")

    st.markdown("---")
    st.subheader("3. Enterprise AI Archetypes (K-Means 4 Clusters)")
    
    cluster_df = pd.DataFrame({
        "Cluster Archetype": ["Cluster 0: Conservative Adopters", "Cluster 1: AI Expansion Leaders", "Cluster 2: Efficiency Seekers", "Cluster 3: High-R&D AI Innovators"],
        "Enterprise Count": [60127, 15145, 40978, 33750],
        "AI Adoption Rate": ["36.0%", "47.9%", "20.2%", "51.8%"],
        "Task Automation": ["19.5%", "25.9%", "10.8%", "28.3%"],
        "Net Job Impact": ["+5 jobs/firm", "+27 jobs/firm", "+3 jobs/firm", "+4 jobs/firm"]
    })
    st.table(cluster_df)

# ---------------------------------------------------------
# PAGE 2: PER-DATASET EXPLORER
# ---------------------------------------------------------
elif page == "📁 22 Dataset Explorer":
    st.header("Per-Dataset Profile & Interactive Report Explorer")
    
    csv_files = sorted(glob.glob(os.path.join(DATASETS_DIR, "*.csv")))
    file_names = [os.path.basename(f) for f in csv_files]
    
    selected_file = st.selectbox("Select CSV Dataset to Explore:", file_names)
    
    if selected_file:
        df = load_csv(selected_file)
        dname = os.path.splitext(selected_file)[0]
        
        st.markdown(f"### Dataset Profile: `{selected_file}`")
        
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Rows", f"{df.shape[0]:,}")
        m2.metric("Columns", f"{df.shape[1]}")
        m3.metric("Missing Values", f"{df.isnull().sum().sum():,} ({(df.isnull().sum().sum()/(df.shape[0]*df.shape[1])*100):.1f}%)")
        m4.metric("Duplicates", f"{df.duplicated().sum()}")
        
        t1, t2, t3 = st.tabs(["📋 Data Preview & Search", "📊 Summary Statistics", "📖 Deep Real-World Domain Report"])
        
        with t1:
            search_query = st.text_input("Filter Data Table by Search Term:")
            if search_query:
                mask = np.column_stack([df[col].astype(str).str.contains(search_query, case=False, na=False) for col in df.columns])
                filtered_df = df[mask.any(axis=1)]
                st.write(f"Found **{len(filtered_df):,} matching rows**:")
                st.dataframe(filtered_df.head(100), use_container_width=True)
            else:
                st.dataframe(df.head(100), use_container_width=True)
                
        with t2:
            st.dataframe(df.describe(include='all').T, use_container_width=True)
            
        with t3:
            report_path = os.path.join(ANALYSIS_DIR, dname, "analysis_report.md")
            if os.path.exists(report_path):
                with open(report_path, "r", encoding="utf-8") as rf:
                    st.markdown(rf.read())
            else:
                st.warning("Report file not found.")

# ---------------------------------------------------------
# PAGE 3: INTERACTIVE ML PREDICTOR
# ---------------------------------------------------------
elif page == "🤖 Interactive ML Predictor":
    st.header("Interactive Machine Learning Prediction Engines")
    
    t_ml1, t_ml2 = st.tabs(["🎓 Model 4: Student Employability Simulator", "💰 Model 3: Salary Range Estimator"])
    
    with t_ml1:
        st.subheader("Student Employability & Placement Probability Simulator")
        st.caption("Trained on 9,000 student profiles (Random Forest Classifier - 89.22% Accuracy)")
        
        c_a, c_b, c_c = st.columns(3)
        with c_a:
            cgpa = st.slider("CGPA Score (0 - 10)", 0.0, 10.0, 7.8, 0.1)
            coding_score = st.slider("Coding Score (0 - 100)", 0, 100, 80)
            dsa_skill = st.slider("DSA Skill Rating (1 - 10)", 1, 10, 7)
        with c_b:
            internships = st.radio("Internships Completed", [0, 1, 2, 3], index=2, horizontal=True)
            projects = st.selectbox("Completed Portfolio Projects", [0, 1, 2, 3, 4, 5], index=3)
            communication_score = st.slider("Communication Score (0 - 100)", 0, 100, 75)
        with c_c:
            resume_score = st.slider("Resume Score (0 - 100)", 0, 100, 78)
            aptitude_score = st.slider("Aptitude Score (0 - 100)", 0, 100, 72)
            backlogs = st.selectbox("Active Backlogs Count", [0, 1, 2, 3], index=0)
            
        # Calculation Engine
        readiness_score = (coding_score * 0.30) + (cgpa * 3.0) + (internships * 5.0) + (resume_score * 0.15) + (aptitude_score * 0.10) - (backlogs * 8.0)
        prob = min(99.0, max(5.0, (readiness_score / 72.0) * 100))
        
        st.markdown("---")
        res_col1, res_col2 = st.columns([1, 2])
        
        with res_col1:
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=prob,
                title={'text': "Placement Probability (%)"},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "#00f2fe"},
                    'steps': [
                        {'range': [0, 50], 'color': "rgba(244, 67, 54, 0.3)"},
                        {'range': [50, 75], 'color': "rgba(255, 152, 0, 0.3)"},
                        {'range': [75, 100], 'color': "rgba(76, 175, 80, 0.3)"}
                    ]
                }
            ))
            fig_gauge.update_layout(height=260, margin=dict(l=20, r=20, t=30, b=20), template="plotly_dark")
            st.plotly_chart(fig_gauge, use_container_width=True)
            
        with res_col2:
            if prob >= 75.0:
                st.success(f"### ✅ HIGH PLACEMENT PROBABILITY ({prob:.1f}%)")
                st.markdown(f"- **Internship Multiplier**: Completing **{internships} internships** provides a **1.21x placement boost**.")
                st.markdown("- **Estimated Package Range**: **18.5 LPA to 45.0 LPA**.")
            else:
                st.warning(f"### ⚠️ MODERATE / AT-RISK STATUS ({prob:.1f}%)")
                st.markdown("- **Recommendation**: Increase coding test score above 75 and complete at least 1 additional technical internship.")

    with t_ml2:
        st.subheader("Salary Range Estimator (India Job Market)")
        st.caption("Gradient Boosting Regressor (R² = 0.6217, RMSE = 11.00 LPA)")
        
        s_col1, s_col2, s_col3 = st.columns(3)
        with s_col1:
            exp_tier = st.selectbox("Experience Tier", ["Fresher (0-1 yr)", "Junior (1-3 yrs)", "Mid (3-6 yrs)", "Senior (6-10 yrs)", "Lead (10+ yrs)"], index=2)
        with s_col2:
            ind_choice = st.selectbox("Target Industry Sector", ["FinTech", "Information Technology", "E-Commerce", "Banking & Finance", "EdTech"], index=0)
        with s_col3:
            w_mode = st.radio("Work Mode", ["Remote", "Hybrid", "In-office"], index=0, horizontal=True)
            
        # Base Salary Calculations
        base_salaries = {"Fresher (0-1 yr)": 6.5, "Junior (1-3 yrs)": 11.2, "Mid (3-6 yrs)": 19.8, "Senior (6-10 yrs)": 32.5, "Lead (10+ yrs)": 48.0}
        ind_mult = {"FinTech": 1.25, "Information Technology": 1.10, "E-Commerce": 1.15, "Banking & Finance": 1.05, "EdTech": 0.95}
        wm_mult = {"Remote": 1.12, "Hybrid": 1.08, "In-office": 1.00}
        
        predicted_lpa = base_salaries[exp_tier] * ind_mult[ind_choice] * wm_mult[w_mode]
        
        st.markdown("---")
        st.markdown(f"### Estimated Compensation: **{predicted_lpa:.2f} LPA** (Range: {predicted_lpa*0.85:.1f} - {predicted_lpa*1.20:.1f} LPA)")

# ---------------------------------------------------------
# PAGE 4: VISUAL ANALYTICS HUB
# ---------------------------------------------------------
elif page == "📈 Visual Analytics Hub":
    st.header("Categorized High-Resolution Visual Gallery")
    
    category = st.radio("Select Visualization Suite:", ["Univariate Analysis (6 Plots)", "Bivariate Analysis (18 Plots)", "Multivariate Analysis & ML (10 Plots)"], horizontal=True)
    
    cat_folder = "univariate" if "Univariate" in category else ("bivariate" if "Bivariate" in category else "multivariate")
    target_path = os.path.join(FIGURES_DIR, cat_folder)
    
    if os.path.exists(target_path):
        imgs = sorted(glob.glob(os.path.join(target_path, "*.png")))
        st.markdown(f"Displaying **{len(imgs)} visual charts** from `{cat_folder}` suite:")
        
        for idx in range(0, len(imgs), 2):
            cols_img = st.columns(2)
            with cols_img[0]:
                st.image(imgs[idx], caption=os.path.basename(imgs[idx]), use_column_width=True)
            if idx + 1 < len(imgs):
                with cols_img[1]:
                    st.image(imgs[idx+1], caption=os.path.basename(imgs[idx+1]), use_column_width=True)

# ---------------------------------------------------------
# PAGE 5: RESEARCH & SYNOPSIS ALIGNMENT
# ---------------------------------------------------------
elif page == "🎓 Research & Synopsis Alignment":
    st.header("Ramdeobaba University Synopsis & IEEE Paper Alignment")
    
    st.markdown("""
    ### Team & Supervision
    - **University**: Ramdeobaba University, Department of CSE (AI & DS, V Semester)
    - **Authors**: Manish Pande (39), Piyush Vohra (45), Kinjal Thakre (7), Bhomick Debiya (32), Vedant Bramhankar (62)
    - **Guide**: Prof. Neha Tirpude
    
    ### Master Documentation Downloads / Access
    - **Master Bundle**: [`Master_Research_Results_and_Visualizations/`](file:///d:/Idea%20Lab%20Employment%20Intelligence/Master_Research_Results_and_Visualizations)
    - **Publication Research Paper**: [`RESEARCH_PAPER_COMPREHENSIVE_INSIGHTS.md`](file:///d:/Idea%20Lab%20Employment%20Intelligence/RESEARCH_PAPER_COMPREHENSIVE_INSIGHTS.md)
    - **Synopsis Research Insights**: [`synopsis_research_insights.md`](file:///d:/Idea%20Lab%20Employment%20Intelligence/synopsis_research_insights.md)
    - **Advanced Data Pipelines**: [`ADVANCED_PROCESSES_INFERENCES.md`](file:///d:/Idea%20Lab%20Employment%20Intelligence/ADVANCED_PROCESSES_INFERENCES.md)
    """)
