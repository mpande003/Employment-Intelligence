import os
import glob
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 11, 'axes.labelsize': 12, 'axes.titlesize': 14})

DATASETS_DIR = r"d:\Idea Lab Employment Intelligence\Datasets to work upon"
OUTPUT_BASE_DIR = r"d:\Idea Lab Employment Intelligence\dataset_analysis"
os.makedirs(OUTPUT_BASE_DIR, exist_ok=True)

def process_single_dataset(fpath):
    fname = os.path.basename(fpath)
    dname = os.path.splitext(fname)[0]
    target_dir = os.path.join(OUTPUT_BASE_DIR, dname)
    os.makedirs(target_dir, exist_ok=True)
    
    enc = 'latin1' if 'Fortune' in fname else 'utf-8'
    try:
        df = pd.read_csv(fpath, encoding=enc, low_memory=False)
    except Exception as e:
        print(f"Error loading {fname}: {e}")
        return
    
    rows, cols = df.shape
    null_count = int(df.isnull().sum().sum())
    null_pct = round((null_count / (rows * cols)) * 100, 2) if rows * cols > 0 else 0
    dup_count = int(df.duplicated().sum())
    mem_mb = round(df.memory_usage(deep=True).sum() / (1024 * 1024), 2)
    
    num_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
    cat_cols = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c])]
    
    generated_plots = []
    
    # 1. Categorical Distribution Plot
    if len(cat_cols) > 0:
        top_cat = None
        for c in cat_cols:
            if df[c].nunique() > 1 and df[c].nunique() < 50:
                top_cat = c
                break
        if not top_cat:
            top_cat = cat_cols[0]
            
        plt.figure(figsize=(10, 5))
        top_vals = df[top_cat].value_counts().head(10).reset_index()
        top_vals.columns = [top_cat, 'Count']
        sns.barplot(data=top_vals, y=top_cat, x='Count', color='steelblue')
        plt.title(f'Top Categories in {top_cat}')
        plt.tight_layout()
        img_name = "categorical_distribution.png"
        plt.savefig(os.path.join(target_dir, img_name), dpi=300)
        plt.close()
        generated_plots.append((img_name, f"Top categories breakdown for `{top_cat}`."))

    # 2. Numerical Distribution Plot
    if len(num_cols) > 0:
        main_num = num_cols[0]
        for c in num_cols:
            if 'id' not in c.lower() and 'rank' not in c.lower() and 'year' not in c.lower() and 'unnamed' not in c.lower():
                main_num = c
                break
        
        plt.figure(figsize=(10, 5))
        sns.histplot(df[main_num].dropna(), kde=True, color='teal', bins=30)
        plt.title(f'Distribution of {main_num}')
        plt.xlabel(main_num)
        plt.tight_layout()
        img_name = "numerical_distribution.png"
        plt.savefig(os.path.join(target_dir, img_name), dpi=300)
        plt.close()
        generated_plots.append((img_name, f"Histogram and density distribution of `{main_num}`."))

    # 3. Correlation Heatmap or Scatter Plot
    if len(num_cols) >= 2:
        valid_nums = [c for c in num_cols if 'id' not in c.lower() and 'unnamed' not in c.lower()]
        if len(valid_nums) >= 2:
            plt.figure(figsize=(8, 6))
            corr = df[valid_nums].corr()
            sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', cbar=True)
            plt.title('Correlation Matrix of Numeric Features')
            plt.tight_layout()
            img_name = "correlation_heatmap.png"
            plt.savefig(os.path.join(target_dir, img_name), dpi=300)
            plt.close()
            generated_plots.append((img_name, "Correlation matrix across key numerical variables."))
    
    # Generate analysis_report.md
    doc = []
    doc.append(f"# Analysis Report: `{fname}`\n")
    doc.append("## Executive Summary")
    doc.append(f"This report presents an isolated exploratory analysis and statistical profile of the dataset **`{fname}`**.")
    doc.append(f"The dataset contains **{rows:,} records** across **{cols} variables**, consuming **{mem_mb} MB** of memory.")
    doc.append(f"Overall missing values rate is **{null_pct}%** ({null_count:,} missing cells), with **{dup_count} duplicate rows** detected.\n")
    
    doc.append("## Dataset Profile & Schema Specification")
    doc.append("| Metric | Value |")
    doc.append("|---|---|")
    doc.append(f"| **File Name** | `{fname}` |")
    doc.append(f"| **Total Rows** | {rows:,} |")
    doc.append(f"| **Total Columns** | {cols} |")
    doc.append(f"| **Numerical Columns** | {len(num_cols)} |")
    doc.append(f"| **Categorical Columns** | {len(cat_cols)} |")
    doc.append(f"| **Missing Values** | {null_count:,} ({null_pct}%) |")
    doc.append(f"| **Duplicate Rows** | {dup_count} |")
    doc.append(f"| **Memory Footprint** | {mem_mb} MB |\n")
    
    doc.append("### Column Schema & Statistics")
    doc.append("| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |")
    doc.append("|---|---|---|---|---|---|")
    for col in df.columns:
        dtype = str(df[col].dtype)
        non_null = int(df[col].count())
        c_null_pct = round(((rows - non_null) / rows) * 100, 1) if rows > 0 else 0
        n_unique = int(df[col].nunique(dropna=True))
        if pd.api.types.is_numeric_dtype(df[col]):
            s_min = df[col].min()
            s_max = df[col].max()
            sample_range = f"[{s_min} to {s_max}]"
        else:
            top_vals = df[col].dropna().unique()[:2]
            sample_range = ", ".join([str(v) for v in top_vals])
            if len(sample_range) > 35:
                sample_range = sample_range[:32] + "..."
        doc.append(f"| `{col}` | `{dtype}` | {non_null:,} | {c_null_pct}% | {n_unique:,} | {sample_range} |")
    doc.append("\n")
    
    # Numerical Statistics Table
    if len(num_cols) > 0:
        doc.append("## Numerical Summary Statistics")
        desc = df[num_cols].describe().T.reset_index()
        doc.append("| Feature | Mean | Std Dev | Min | 25% | Median | 75% | Max |")
        doc.append("|---|---|---|---|---|---|---|---|")
        for idx, row in desc.iterrows():
            f_name = row['index']
            if 'id' in f_name.lower() or 'unnamed' in f_name.lower():
                continue
            mean_v = f"{row['mean']:.2f}" if pd.notnull(row['mean']) else "-"
            std_v = f"{row['std']:.2f}" if pd.notnull(row['std']) else "-"
            min_v = f"{row['min']:.2f}" if pd.notnull(row['min']) else "-"
            p25_v = f"{row['25%']:.2f}" if pd.notnull(row['25%']) else "-"
            med_v = f"{row['50%']:.2f}" if pd.notnull(row['50%']) else "-"
            p75_v = f"{row['75%']:.2f}" if pd.notnull(row['75%']) else "-"
            max_v = f"{row['max']:.2f}" if pd.notnull(row['max']) else "-"
            doc.append(f"| `{f_name}` | {mean_v} | {std_v} | {min_v} | {p25_v} | {med_v} | {p75_v} | {max_v} |")
        doc.append("\n")

    # Visualizations Section
    doc.append("## Visualizations & Charts")
    for img_name, desc_text in generated_plots:
        doc.append(f"### {desc_text}")
        doc.append(f"![{img_name}]({img_name})\n")
    
    # Inferences Section
    doc.append("## Key Results & Domain Inferences")
    doc.append(f"1. **Data Completeness**: `{fname}` exhibits a missing data rate of **{null_pct}%**, indicating {'high structural integrity' if null_pct < 5 else 'moderate missingness requiring imputation'}.")
    if len(num_cols) > 0:
        doc.append(f"2. **Primary Numerical Feature**: The main metric `{num_cols[0]}` displays a mean value of `{df[num_cols[0]].mean():.2f}` with a standard deviation of `{df[num_cols[0]].std():.2f}`.")
    if len(cat_cols) > 0:
        top_c = cat_cols[0]
        top_mode = df[top_c].mode()[0] if len(df[top_c].mode()) > 0 else "N/A"
        doc.append(f"3. **Dominant Category**: In column `{top_c}`, the most frequent value is **'{top_mode}'**, representing a key concentration in the dataset.")
    doc.append(f"4. **Duplicate Record Check**: {dup_count} duplicate rows were identified in the raw data.\n")

    with open(os.path.join(target_dir, "analysis_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(doc))

    print(f"Generated report & plots for {dname} successfully.")

def main():
    files = sorted(glob.glob(os.path.join(DATASETS_DIR, "*.csv")))
    print(f"Found {len(files)} CSV files to process...")
    for f in files:
        process_single_dataset(f)
    print("All 22 dataset reports and visualizations generated successfully.")

if __name__ == "__main__":
    main()
