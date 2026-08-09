# Step-by-Step Deployment Guide: Workforce Intelligence Framework

This guide provides step-by-step instructions to deploy your Streamlit Web Application (`app.py`) to the cloud so anyone can access it via a public URL.

---

## Pre-Requisite Deployment Files Created

All required configuration files have been pre-configured in your workspace:
- **`requirements.txt`**: Specifies all Python library dependencies (`streamlit`, `plotly`, `scikit-learn`, `pandas`, `seaborn`).
- **`.streamlit/config.toml`**: Custom dark theme, primary cyan color `#00f2fe`, and port settings.
- **`Procfile`**: Web process start command for Render / Heroku / Railway.
- **`render.yaml`**: Automatic service blueprint for Render.com.

---

## Method 1: Deploy on Streamlit Community Cloud (Recommended - 100% Free)

Streamlit Community Cloud is the fastest, easiest way to host Streamlit applications directly from GitHub.

### Step 1: Push Code to GitHub
Open your terminal in `d:\Idea Lab Employment Intelligence` and run:

```bash
git init
git add .
git commit -m "Deploy Workforce Intelligence Framework App"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY_NAME.git
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud
1. Go to **[share.streamlit.io](https://share.streamlit.io/)** and sign in with your GitHub account.
2. Click **"New app"**.
3. Select your GitHub repository (`YOUR_REPOSITORY_NAME`), branch (`main`), and set **Main file path** to: `app.py`.
4. Click **"Deploy!"**.
5. Within 1-2 minutes, your live web dashboard will be live at:  
   `https://YOUR_APP_NAME.streamlit.app`

---

## Method 2: Deploy on Render.com (Specified in Synopsis)

Render allows free hosting of Python web services.

### Step 1: Push Project to GitHub (Same as Method 1)

### Step 2: Deploy on Render
1. Go to **[dashboard.render.com](https://dashboard.render.com/)** and sign in.
2. Click **"New +"** $\rightarrow$ **"Web Service"**.
3. Connect your GitHub repository.
4. Render will automatically detect `render.yaml` or you can manually enter:
   - **Name**: `workforce-intelligence-framework`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
5. Click **"Create Web Service"**.
6. Your app will be live at:  
   `https://workforce-intelligence-framework.onrender.com`

---

## Method 3: Share on Local Network (Immediate Access)

To share the app with team members on the same Wi-Fi network without pushing to GitHub:

Run in terminal:
```bash
streamlit run app.py --server.address 0.0.0.0
```

Streamlit will print your **Network URL** (e.g. `http://192.168.1.XX:8501`). Any device connected to your local network can open that URL to view the live dashboard!
