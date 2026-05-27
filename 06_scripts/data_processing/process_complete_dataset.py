"""
BoxOffice CARTEL - Process Complete Indian Movies Dataset
Use ALL Telugu and Tamil movies (no year filtering)
"""

import pandas as pd
import shutil
from pathlib import Path
import json

# Define paths
PROJECT_ROOT = Path(r"D:\forge\boxoffice-cartel")
SOURCE_CSV = PROJECT_ROOT / "data_collection" / "raw_data" / "indian movies.csv"
RAW_DATA_DIR = PROJECT_ROOT / "raw_data"
INDIAN_MOVIES_DIR = RAW_DATA_DIR / "indian_movies"
TOLLYWOOD_DIR = RAW_DATA_DIR / "tollywood"
KOLLYWOOD_DIR = RAW_DATA_DIR / "kollywood"

print("=" * 70)
print("🎬 BoxOffice CARTEL - Complete Dataset Processing")
print("=" * 70)

# Create directories
for dir_path in [RAW_DATA_DIR, INDIAN_MOVIES_DIR, TOLLYWOOD_DIR, KOLLYWOOD_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# Copy source file
print("\n📦 Copying source dataset...")
complete_csv = INDIAN_MOVIES_DIR / "indian_movies_complete.csv"
if SOURCE_CSV.exists():
    shutil.copy2(SOURCE_CSV, complete_csv)
    print(f"   ✅ Copied to: {complete_csv.relative_to(PROJECT_ROOT)}")

# Load dataset
print("\n📊 Loading complete dataset...")
df = pd.read_csv(complete_csv)

# Clean data
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
df = df.dropna(subset=['Year'])
df['Year'] = df['Year'].astype(int)
df['Language'] = df['Language'].str.strip().str.lower()

print(f"   ✅ Total movies: {len(df):,}")
print(f"   ✅ Year range: {df['Year'].min()} - {df['Year'].max()}")

# Language distribution
print("\n🌍 Language Distribution:")
for lang, count in df['Language'].value_counts().head(10).items():
    pct = (count / len(df)) * 100
    print(f"   {lang:15} : {count:6,} ({pct:5.2f}%)")

# Extract ALL Telugu movies (Tollywood)
print("\n🎬 Processing Tollywood (Telugu) - COMPLETE DATASET...")
tollywood = df[df['Language'] == 'telugu'].copy()

print(f"   ✅ Total Telugu movies: {len(tollywood):,}")
print(f"   ✅ Year range: {tollywood['Year'].min()} - {tollywood['Year'].max()}")
if 'Rating(10)' in tollywood.columns:
    avg_rating = pd.to_numeric(tollywood['Rating(10)'], errors='coerce').mean()
    print(f"   ✅ Average rating: {avg_rating:.2f}/10")

# Save complete Tollywood
tollywood_file = TOLLYWOOD_DIR / "tollywood_complete.csv"
tollywood.to_csv(tollywood_file, index=False)
print(f"   💾 Saved: {tollywood_file.relative_to(PROJECT_ROOT)}")

# Extract ALL Tamil movies (Kollywood)
print("\n🎬 Processing Kollywood (Tamil) - COMPLETE DATASET...")
kollywood = df[df['Language'] == 'tamil'].copy()

print(f"   ✅ Total Tamil movies: {len(kollywood):,}")
print(f"   ✅ Year range: {kollywood['Year'].min()} - {kollywood['Year'].max()}")
if 'Rating(10)' in kollywood.columns:
    avg_rating = pd.to_numeric(kollywood['Rating(10)'], errors='coerce').mean()
    print(f"   ✅ Average rating: {avg_rating:.2f}/10")

# Save complete Kollywood
kollywood_file = KOLLYWOOD_DIR / "kollywood_complete.csv"
kollywood.to_csv(kollywood_file, index=False)
print(f"   💾 Saved: {kollywood_file.relative_to(PROJECT_ROOT)}")

# Generate summary
print("\n📋 Generating summary...")
summary = {
    "dataset": "50,000+ Indian Movies (Complete)",
    "total_indian_movies": len(df),
    "year_range": f"{df['Year'].min()}-{df['Year'].max()}",
    "tollywood": {
        "total_movies": len(tollywood),
        "year_range": f"{tollywood['Year'].min()}-{tollywood['Year'].max()}",
        "file": str(tollywood_file.relative_to(PROJECT_ROOT))
    },
    "kollywood": {
        "total_movies": len(kollywood),
        "year_range": f"{kollywood['Year'].min()}-{kollywood['Year'].max()}",
        "file": str(kollywood_file.relative_to(PROJECT_ROOT))
    },
    "combined_total": len(tollywood) + len(kollywood)
}

summary_file = RAW_DATA_DIR / "dataset_summary.json"
with open(summary_file, 'w') as f:
    json.dump(summary, f, indent=2)

# Final summary
print("\n" + "=" * 70)
print("✅ COMPLETE DATASET PROCESSING FINISHED!")
print("=" * 70)
print(f"\n📊 Final Summary:")
print(f"   Total Indian Movies: {len(df):,}")
print(f"   Tollywood (Telugu): {len(tollywood):,} movies ({tollywood['Year'].min()}-{tollywood['Year'].max()})")
print(f"   Kollywood (Tamil): {len(kollywood):,} movies ({kollywood['Year'].min()}-{kollywood['Year'].max()})")
print(f"   Combined Total: {len(tollywood) + len(kollywood):,} movies")

print(f"\n📁 Output Files:")
print(f"   ✅ {tollywood_file.relative_to(PROJECT_ROOT)}")
print(f"   ✅ {kollywood_file.relative_to(PROJECT_ROOT)}")
print(f"   ✅ {summary_file.relative_to(PROJECT_ROOT)}")

print(f"\n🎉 Ready for Snowflake import!")
print("=" * 70)
