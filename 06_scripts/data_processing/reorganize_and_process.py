"""
BoxOffice CARTEL - Reorganize Folder Structure and Process Indian Movies Data
Move the CSV to proper location and filter for Telugu/Tamil movies
"""

import pandas as pd
import shutil
from pathlib import Path
import json

# Define paths
PROJECT_ROOT = Path(r"D:\forge\boxoffice-cartel")
OLD_CSV_PATH = PROJECT_ROOT / "data_collection" / "raw_data" / "indian movies.csv"
NEW_RAW_DATA_DIR = PROJECT_ROOT / "raw_data"
INDIAN_MOVIES_DIR = NEW_RAW_DATA_DIR / "indian_movies"
TOLLYWOOD_DIR = NEW_RAW_DATA_DIR / "tollywood"
KOLLYWOOD_DIR = NEW_RAW_DATA_DIR / "kollywood"

print("=" * 70)
print("🎬 BoxOffice CARTEL - Folder Reorganization & Data Processing")
print("=" * 70)

# Step 1: Create new folder structure
print("\n📁 Step 1: Creating new folder structure...")
for dir_path in [NEW_RAW_DATA_DIR, INDIAN_MOVIES_DIR, TOLLYWOOD_DIR, KOLLYWOOD_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)
    print(f"   ✅ {dir_path.relative_to(PROJECT_ROOT)}")

# Step 2: Move CSV to proper location
print("\n📦 Step 2: Moving CSV file...")
new_csv_path = INDIAN_MOVIES_DIR / "indian_movies_complete.csv"

if OLD_CSV_PATH.exists():
    shutil.copy2(OLD_CSV_PATH, new_csv_path)
    print(f"   ✅ Copied: {OLD_CSV_PATH.name}")
    print(f"   ✅ To: {new_csv_path.relative_to(PROJECT_ROOT)}")
else:
    print(f"   ❌ Source file not found: {OLD_CSV_PATH}")
    exit(1)

# Step 3: Load and analyze dataset
print("\n📊 Step 3: Loading and analyzing dataset...")
df = pd.read_csv(new_csv_path)

# Clean Year column
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
df = df.dropna(subset=['Year'])
df['Year'] = df['Year'].astype(int)

# Clean Language column
df['Language'] = df['Language'].str.strip().str.lower()

print(f"   ✅ Total movies loaded: {len(df):,}")
print(f"   ✅ Year range: {df['Year'].min()} - {df['Year'].max()}")

# Step 4: Show language distribution
print("\n🌍 Step 4: Language Distribution (Top 10):")
lang_dist = df['Language'].value_counts().head(10)
for lang, count in lang_dist.items():
    pct = (count / len(df)) * 100
    print(f"   {lang:15} : {count:6,} ({pct:5.2f}%)")

# Step 5: Filter Telugu movies (Tollywood)
print("\n🎬 Step 5: Filtering Tollywood (Telugu) movies...")
tollywood = df[df['Language'] == 'telugu'].copy()
tollywood_1990 = tollywood[(tollywood['Year'] >= 1990) & (tollywood['Year'] <= 2024)]

print(f"   ✅ Total Telugu movies: {len(tollywood):,}")
print(f"   ✅ Telugu (1990-2024): {len(tollywood_1990):,}")
print(f"   ✅ Year range: {tollywood_1990['Year'].min()} - {tollywood_1990['Year'].max()}")

if 'Rating(10)' in tollywood_1990.columns:
    avg_rating = pd.to_numeric(tollywood_1990['Rating(10)'], errors='coerce').mean()
    print(f"   ✅ Average rating: {avg_rating:.2f}/10")

# Save Tollywood data
tollywood_file = TOLLYWOOD_DIR / "tollywood_1990_2024.csv"
tollywood_1990.to_csv(tollywood_file, index=False)
print(f"   💾 Saved: {tollywood_file.relative_to(PROJECT_ROOT)}")

# Step 6: Filter Tamil movies (Kollywood)
print("\n🎬 Step 6: Filtering Kollywood (Tamil) movies...")
kollywood = df[df['Language'] == 'tamil'].copy()
kollywood_1990 = kollywood[(kollywood['Year'] >= 1990) & (kollywood['Year'] <= 2024)]

print(f"   ✅ Total Tamil movies: {len(kollywood):,}")
print(f"   ✅ Tamil (1990-2024): {len(kollywood_1990):,}")
print(f"   ✅ Year range: {kollywood_1990['Year'].min()} - {kollywood_1990['Year'].max()}")

if 'Rating(10)' in kollywood_1990.columns:
    avg_rating = pd.to_numeric(kollywood_1990['Rating(10)'], errors='coerce').mean()
    print(f"   ✅ Average rating: {avg_rating:.2f}/10")

# Save Kollywood data
kollywood_file = KOLLYWOOD_DIR / "kollywood_1990_2024.csv"
kollywood_1990.to_csv(kollywood_file, index=False)
print(f"   💾 Saved: {kollywood_file.relative_to(PROJECT_ROOT)}")

# Step 7: Generate summary report
print("\n📋 Step 7: Generating summary report...")
summary = {
    "source_dataset": {
        "name": "50,000+ Indian Movies Dataset",
        "total_movies": len(df),
        "year_range": f"{df['Year'].min()}-{df['Year'].max()}",
        "source_file": str(new_csv_path.relative_to(PROJECT_ROOT))
    },
    "tollywood": {
        "total_movies": len(tollywood),
        "filtered_1990_2024": len(tollywood_1990),
        "year_range": f"{tollywood_1990['Year'].min()}-{tollywood_1990['Year'].max()}",
        "output_file": str(tollywood_file.relative_to(PROJECT_ROOT))
    },
    "kollywood": {
        "total_movies": len(kollywood),
        "filtered_1990_2024": len(kollywood_1990),
        "year_range": f"{kollywood_1990['Year'].min()}-{kollywood_1990['Year'].max()}",
        "output_file": str(kollywood_file.relative_to(PROJECT_ROOT))
    },
    "combined_total_1990_2024": len(tollywood_1990) + len(kollywood_1990)
}

summary_file = NEW_RAW_DATA_DIR / "processing_summary.json"
with open(summary_file, 'w') as f:
    json.dump(summary, f, indent=2)

print(f"   💾 Summary saved: {summary_file.relative_to(PROJECT_ROOT)}")

# Step 8: Final summary
print("\n" + "=" * 70)
print("✅ PROCESSING COMPLETE!")
print("=" * 70)
print(f"\n📊 Summary:")
print(f"   Total Indian movies: {len(df):,}")
print(f"   Tollywood (1990-2024): {len(tollywood_1990):,} movies")
print(f"   Kollywood (1990-2024): {len(kollywood_1990):,} movies")
print(f"   Combined Total: {len(tollywood_1990) + len(kollywood_1990):,} movies")

print(f"\n📁 New Folder Structure:")
print(f"   {PROJECT_ROOT.name}/")
print(f"   ├── raw_data/")
print(f"   │   ├── indian_movies/")
print(f"   │   │   └── indian_movies_complete.csv ({len(df):,} movies)")
print(f"   │   ├── tollywood/")
print(f"   │   │   └── tollywood_1990_2024.csv ({len(tollywood_1990):,} movies)")
print(f"   │   └── kollywood/")
print(f"   │       └── kollywood_1990_2024.csv ({len(kollywood_1990):,} movies)")

print(f"\n🎉 Ready for next steps:")
print(f"   1. Download Hollywood dataset (TMDB 5000)")
print(f"   2. Set up Snowflake database")
print(f"   3. Load data into Bronze layer")

print("\n" + "=" * 70)
