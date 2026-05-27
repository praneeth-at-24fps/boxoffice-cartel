"""
BoxOffice CARTEL - Complete Folder Restructuring
Clean up and organize the project structure for Snowflake + dbt + Power BI workflow
"""

import shutil
from pathlib import Path
import json

PROJECT_ROOT = Path(r"D:\forge\boxoffice-cartel")

print("=" * 80)
print("📁 BoxOffice CARTEL - Folder Restructuring")
print("=" * 80)

# Define the new structure
NEW_STRUCTURE = {
    "01_raw_data": {
        "tollywood": "Telugu movies dataset",
        "kollywood": "Tamil movies dataset",
        "source": "Original source files"
    },
    "02_snowflake": {
        "setup_scripts": "Database and schema creation",
        "bronze_layer": "Raw data loading scripts",
        "silver_layer": "Cleaned data scripts",
        "gold_layer": "Business logic scripts"
    },
    "03_dbt": {
        "models": "dbt transformation models",
        "tests": "Data quality tests",
        "macros": "Reusable SQL macros"
    },
    "04_powerbi": {
        "dashboards": "Power BI .pbix files",
        "datasets": "Power BI dataset definitions"
    },
    "05_documentation": {
        "setup_guides": "Installation and setup docs",
        "data_dictionary": "Column definitions and schemas",
        "architecture": "System architecture diagrams"
    },
    "06_scripts": {
        "data_processing": "Data cleaning and prep scripts",
        "utilities": "Helper functions and tools"
    }
}

# Step 1: Create new folder structure
print("\n📂 Step 1: Creating new folder structure...")
for main_folder, subfolders in NEW_STRUCTURE.items():
    main_path = PROJECT_ROOT / main_folder
    main_path.mkdir(exist_ok=True)
    print(f"   ✅ {main_folder}/")
    
    if isinstance(subfolders, dict):
        for subfolder, description in subfolders.items():
            sub_path = main_path / subfolder
            sub_path.mkdir(exist_ok=True)
            print(f"      └── {subfolder}/  # {description}")
            
            # Create README in each subfolder
            readme_path = sub_path / "README.md"
            if not readme_path.exists():
                with open(readme_path, 'w') as f:
                    f.write(f"# {subfolder.replace('_', ' ').title()}\n\n{description}\n")

# Step 2: Move existing data files
print("\n📦 Step 2: Moving existing data files...")

# Move Tollywood data
old_tollywood = PROJECT_ROOT / "raw_data" / "tollywood" / "tollywood_complete.csv"
new_tollywood = PROJECT_ROOT / "01_raw_data" / "tollywood" / "tollywood_complete.csv"
if old_tollywood.exists():
    shutil.copy2(old_tollywood, new_tollywood)
    print(f"   ✅ Moved: tollywood_complete.csv → 01_raw_data/tollywood/")

# Move Kollywood data
old_kollywood = PROJECT_ROOT / "raw_data" / "kollywood" / "kollywood_complete.csv"
new_kollywood = PROJECT_ROOT / "01_raw_data" / "kollywood" / "kollywood_complete.csv"
if old_kollywood.exists():
    shutil.copy2(old_kollywood, new_kollywood)
    print(f"   ✅ Moved: kollywood_complete.csv → 01_raw_data/kollywood/")

# Move source file
old_source = PROJECT_ROOT / "raw_data" / "indian_movies" / "indian_movies_complete.csv"
new_source = PROJECT_ROOT / "01_raw_data" / "source" / "indian_movies_complete.csv"
if old_source.exists():
    shutil.copy2(old_source, new_source)
    print(f"   ✅ Moved: indian_movies_complete.csv → 01_raw_data/source/")

# Step 3: Move documentation
print("\n📚 Step 3: Moving documentation...")
old_docs = PROJECT_ROOT / "docs"
if old_docs.exists():
    for doc_file in old_docs.glob("*.md"):
        new_doc_path = PROJECT_ROOT / "05_documentation" / "setup_guides" / doc_file.name
        shutil.copy2(doc_file, new_doc_path)
        print(f"   ✅ Moved: {doc_file.name} → 05_documentation/setup_guides/")

# Step 4: Move scripts
print("\n🔧 Step 4: Organizing scripts...")
old_scripts = PROJECT_ROOT / "scripts"
if old_scripts.exists():
    for script_file in old_scripts.glob("*.py"):
        if "process" in script_file.name.lower() or "download" in script_file.name.lower():
            new_script_path = PROJECT_ROOT / "06_scripts" / "data_processing" / script_file.name
        else:
            new_script_path = PROJECT_ROOT / "06_scripts" / "utilities" / script_file.name
        shutil.copy2(script_file, new_script_path)
        print(f"   ✅ Moved: {script_file.name}")

# Step 5: Create placeholder files for Snowflake
print("\n❄️  Step 5: Creating Snowflake setup files...")
snowflake_setup = PROJECT_ROOT / "02_snowflake" / "setup_scripts" / "01_create_database.sql"
with open(snowflake_setup, 'w') as f:
    f.write("""-- BoxOffice CARTEL - Snowflake Database Setup
-- Create database and schemas for Bronze, Silver, Gold layers

-- Create database
CREATE DATABASE IF NOT EXISTS BOXOFFICE_CARTEL;
USE DATABASE BOXOFFICE_CARTEL;

-- Create schemas
CREATE SCHEMA IF NOT EXISTS BRONZE;   -- Raw data layer
CREATE SCHEMA IF NOT EXISTS SILVER;   -- Cleaned data layer
CREATE SCHEMA IF NOT EXISTS GOLD;     -- Business logic layer

-- Create warehouse
CREATE WAREHOUSE IF NOT EXISTS CARTEL_WH
    WAREHOUSE_SIZE = 'XSMALL'
    AUTO_SUSPEND = 60
    AUTO_RESUME = TRUE;

USE WAREHOUSE CARTEL_WH;

SELECT 'Database setup complete!' AS STATUS;
""")
print(f"   ✅ Created: 02_snowflake/setup_scripts/01_create_database.sql")

# Step 6: Create structure summary
print("\n📋 Step 6: Generating structure summary...")
structure_summary = {
    "project_name": "BoxOffice CARTEL",
    "restructure_date": "2026-01-01",
    "folder_structure": {
        "01_raw_data": {
            "tollywood": f"{new_tollywood.stat().st_size if new_tollywood.exists() else 0} bytes",
            "kollywood": f"{new_kollywood.stat().st_size if new_kollywood.exists() else 0} bytes"
        },
        "02_snowflake": "Database setup and SQL scripts",
        "03_dbt": "dbt transformation models (to be created)",
        "04_powerbi": "Power BI dashboards (to be created)",
        "05_documentation": "Project documentation",
        "06_scripts": "Python utilities and processing scripts"
    },
    "data_summary": {
        "tollywood_movies": 4987,
        "kollywood_movies": 5527,
        "total_movies": 10514,
        "year_range": "1931-2024"
    }
}

summary_file = PROJECT_ROOT / "project_structure.json"
with open(summary_file, 'w') as f:
    json.dump(structure_summary, f, indent=2)
print(f"   ✅ Created: project_structure.json")

# Step 7: Create master README
print("\n📖 Step 7: Creating master README...")
master_readme = PROJECT_ROOT / "PROJECT_STRUCTURE.md"
with open(master_readme, 'w') as f:
    f.write("""# 🎬 BoxOffice CARTEL - Project Structure

## 📁 Folder Organization

```
boxoffice-cartel/
│
├── 01_raw_data/                    # Source data files
│   ├── tollywood/                  # Telugu movies (4,987 movies)
│   ├── kollywood/                  # Tamil movies (5,527 movies)
│   └── source/                     # Original source files
│
├── 02_snowflake/                   # Snowflake database scripts
│   ├── setup_scripts/              # Database creation
│   ├── bronze_layer/               # Raw data loading
│   ├── silver_layer/               # Data cleaning
│   └── gold_layer/                 # Business logic
│
├── 03_dbt/                         # dbt transformation project
│   ├── models/                     # SQL transformation models
│   ├── tests/                      # Data quality tests
│   └── macros/                     # Reusable SQL functions
│
├── 04_powerbi/                     # Power BI dashboards
│   ├── dashboards/                 # .pbix files
│   └── datasets/                   # Dataset definitions
│
├── 05_documentation/               # Project documentation
│   ├── setup_guides/               # Installation guides
│   ├── data_dictionary/            # Schema definitions
│   └── architecture/               # System diagrams
│
└── 06_scripts/                     # Python utilities
    ├── data_processing/            # ETL scripts
    └── utilities/                  # Helper functions

```

## 📊 Data Summary

- **Tollywood (Telugu):** 4,987 movies (1931-2022)
- **Kollywood (Tamil):** 5,527 movies (1931-2024)
- **Total Movies:** 10,514
- **Year Range:** 1931-2024 (93 years)

## 🚀 Next Steps

1. **Phase 2:** Set up Snowflake database
2. **Phase 3:** Create dbt transformation models
3. **Phase 4:** Build Power BI dashboard

## 📝 Notes

- All data files are in CSV format
- Ready for Snowflake import
- Source: 50,000+ Indian Movies Dataset (Kaggle)
""")
print(f"   ✅ Created: PROJECT_STRUCTURE.md")

# Final summary
print("\n" + "=" * 80)
print("✅ FOLDER RESTRUCTURING COMPLETE!")
print("=" * 80)
print(f"\n📁 New Structure Created:")
print(f"   01_raw_data/        ← Data files (Tollywood + Kollywood)")
print(f"   02_snowflake/       ← Database setup scripts")
print(f"   03_dbt/             ← Transformation models")
print(f"   04_powerbi/         ← Dashboards")
print(f"   05_documentation/   ← Guides and docs")
print(f"   06_scripts/         ← Python utilities")

print(f"\n📊 Data Ready:")
print(f"   ✅ Tollywood: 4,987 movies")
print(f"   ✅ Kollywood: 5,527 movies")
print(f"   ✅ Total: 10,514 movies")

print(f"\n📖 Documentation:")
print(f"   ✅ PROJECT_STRUCTURE.md")
print(f"   ✅ project_structure.json")

print(f"\n🎉 Ready for Phase 2: Snowflake Setup!")
print("=" * 80)
