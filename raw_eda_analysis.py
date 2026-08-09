import os
import glob
import pandas as pd
import numpy as np
import json

DATASETS_DIR = r"d:\Idea Lab Employment Intelligence\Datasets to work upon"
OUTPUT_DIR = r"d:\Idea Lab Employment Intelligence"

def load_dataset(filepath):
    fname = os.path.basename(filepath)
    encoding = 'utf-8'
    if 'Fortune' in fname:
        encoding = 'latin1'
    try:
        df = pd.read_csv(filepath, encoding=encoding, low_memory=False)
        return df, None
    except Exception as e:
        return None, str(e)

def generate_inventory_and_raw_eda():
    files = sorted(glob.glob(os.path.join(DATASETS_DIR, "*.csv")))
    inventory = []
    
    markdown_inventory = []
    markdown_inventory.append("# Dataset Inventory & Schema Specification\n")
    markdown_inventory.append("This document provides a comprehensive inventory and pre-cleaning schema catalog of all 22 datasets in `Datasets to work upon`.\n")
    markdown_inventory.append("## Executive Summary\n")
    markdown_inventory.append(f"- **Total Datasets Cataloged**: {len(files)}")
    
    total_rows = 0
    total_cols = 0
    
    dataset_details = {}

    for fpath in files:
        fname = os.path.basename(fpath)
        df, err = load_dataset(fpath)
        if err:
            print(f"Error loading {fname}: {err}")
            continue
        
        rows, cols = df.shape
        total_rows += rows
        total_cols += cols
        
        null_count = int(df.isnull().sum().sum())
        null_pct = round((null_count / (rows * cols)) * 100, 2) if rows * cols > 0 else 0
        dup_count = int(df.duplicated().sum())
        
        numeric_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
        categorical_cols = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c])]
        
        # Memory footprint
        mem_mb = round(df.memory_usage(deep=True).sum() / (1024 * 1024), 2)
        
        info = {
            "filename": fname,
            "rows": rows,
            "cols": cols,
            "null_count": null_count,
            "null_pct": null_pct,
            "dup_count": dup_count,
            "memory_mb": mem_mb,
            "numeric_cols_count": len(numeric_cols),
            "categorical_cols_count": len(categorical_cols),
            "columns": list(df.columns)
        }
        inventory.append(info)
        dataset_details[fname] = {
            "df": df,
            "info": info
        }

    markdown_inventory.append(f"- **Total Combined Records**: {total_rows:,}")
    markdown_inventory.append(f"- **Total Dataset Columns**: {total_cols}\n")
    
    markdown_inventory.append("## Common Key Matrix\n")
    markdown_inventory.append("| Key Domain | Common Column Names | Primary Datasets Containing Key |")
    markdown_inventory.append("|---|---|---|")
    markdown_inventory.append("| **Company** | `Company`, `company`, `company_name`, `Company Name` | `tech_layoffs_hiring_trends_elite_v2`, `tech_employment_2000_2025`, `Cleaned_tech_layoffs`, `tech_layoffs_2026_tracker`, `india_job_market_2024_2026`, `Forbes_2000_Companies_2026`, `Fortune_20500_20Companies_20US`, `job_skills` |")
    markdown_inventory.append("| **Industry / Sector** | `Industry`, `industry`, `sector`, `Category` | `tech_layoffs_hiring_trends_elite_v2`, `ai_company_adoption`, `ai_job_market_insights`, `Cleaned_tech_layoffs`, `india_job_market_2024_2026`, `Forbes_2000_Companies_2026` |")
    markdown_inventory.append("| **Job Title / Role** | `Job_Title`, `job_title`, `Title`, `Role`, `job_role`, `top_hiring_role` | `AI_Impact_on_Jobs_2030`, `ai_job_market_insights`, `india_job_market_2024_2026`, `job_market`, `student_placement_salary_elite_v2`, `tech_hiring_trends_2025_2026` |")
    markdown_inventory.append("| **Skills** | `Required_Skills`, `Skills_Required`, `skills`, `Skills`, `Transferable_Skills` | `ai_job_market_insights`, `india_job_market_2024_2026`, `job_market`, `coursera_course_dataset_v3`, `tech_hiring_trends_2025_2026`, `career_skills_transition_matrix` |")
    markdown_inventory.append("| **Geography** | `Country`, `country`, `Location`, `City`, `Region` | `ai_company_adoption`, `Cleaned_tech_layoffs`, `global_ai_workforce_automation_2015_2025`, `india_job_market_2024_2026`, `country_ai_index`, `ai_index_main` |")
    markdown_inventory.append("| **Temporal** | `Year`, `year`, `Date`, `layoff_date`, `survey_year`, `Posting_date` | `tech_employment_2000_2025`, `ai_company_adoption`, `Cleaned_tech_layoffs`, `tech_layoffs_2026_tracker`, `global_ai_workforce_automation_2015_2025` |\n")
    
    markdown_inventory.append("## Detailed Dataset Inventory\n")

    for item in inventory:
        fname = item["filename"]
        df = dataset_details[fname]["df"]
        markdown_inventory.append(f"### `{fname}`")
        markdown_inventory.append(f"- **Dimensions**: {item['rows']:,} rows × {item['cols']} columns")
        markdown_inventory.append(f"- **Memory Usage**: {item['memory_mb']} MB")
        markdown_inventory.append(f"- **Missing Values**: {item['null_count']:,} ({item['null_pct']}%)")
        markdown_inventory.append(f"- **Duplicate Rows**: {item['dup_count']:,}")
        markdown_inventory.append("- **Column Schema & Statistics**:\n")
        
        markdown_inventory.append("| Column Name | Data Type | Non-Null Count | Null % | Unique Values | Sample / Range |")
        markdown_inventory.append("|---|---|---|---|---|---|")
        
        for col in df.columns:
            dtype = str(df[col].dtype)
            non_null = int(df[col].count())
            c_null_pct = round(((len(df) - non_null) / len(df)) * 100, 1) if len(df) > 0 else 0
            n_unique = int(df[col].nunique(dropna=True))
            
            if pd.api.types.is_numeric_dtype(df[col]):
                c_min = df[col].min()
                c_max = df[col].max()
                sample_range = f"Range: [{c_min} to {c_max}]"
            else:
                top_vals = df[col].dropna().unique()[:2]
                sample_range = ", ".join([str(v) for v in top_vals])
                if len(sample_range) > 40:
                    sample_range = sample_range[:37] + "..."
            
            markdown_inventory.append(f"| `{col}` | `{dtype}` | {non_null:,} | {c_null_pct}% | {n_unique:,} | {sample_range} |")
        
        markdown_inventory.append("\n")

    with open(os.path.join(OUTPUT_DIR, "dataset_inventory.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(markdown_inventory))

    print(f"Generated dataset_inventory.md successfully with {len(files)} datasets.")
    return dataset_details

if __name__ == "__main__":
    generate_inventory_and_raw_eda()
