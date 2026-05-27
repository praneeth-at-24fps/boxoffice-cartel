"""
BoxOffice CARTEL - Download and Filter Indian Movies Dataset
Download from Kaggle and filter for Telugu (Tollywood) and Tamil (Kollywood)

Prerequisites:
1. Install Kaggle API: pip install kaggle
2. Set up Kaggle API credentials:
   - Go to https://www.kaggle.com/settings
   - Click "Create New API Token"
   - Save kaggle.json to: C:/Users/<username>/.kaggle/kaggle.json
"""

import os
import pandas as pd
from pathlib import Path
import json

# Paths
PROJECT_ROOT = Path(__file__).parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "raw_data"
INDIAN_MOVIES_DIR = RAW_DATA_DIR / "indian_movies"
TOLLYWOOD_DIR = RAW_DATA_DIR / "tollywood"
KOLLYWOOD_DIR = RAW_DATA_DIR / "kollywood"

# Create directories
for dir_path in [INDIAN_MOVIES_DIR, TOLLYWOOD_DIR, KOLLYWOOD_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

def check_kaggle_setup():
    """Check if Kaggle API is set up"""
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    
    if not kaggle_json.exists():
        print("❌ Kaggle API not configured!")
        print("\n📝 Setup Instructions:")
        print("1. Go to: https://www.kaggle.com/settings")
        print("2. Scroll to 'API' section")
        print("3. Click 'Create New API Token'")
        print(f"4. Save kaggle.json to: {kaggle_json}")
        print("\n💡 Or manually download the dataset from:")
        print("   https://www.kaggle.com/datasets/nareshbhat/indian-moviesimdb")
        return False
    
    print("✅ Kaggle API configured")
    return True

def download_dataset():
    """Download the Indian movies dataset from Kaggle"""
    print("\n" + "=" * 60)
    print("📥 Downloading 50,000+ Indian Movies Dataset")
    print("=" * 60)
    
    try:
        import kaggle
        
        # Download dataset
        dataset_name = "nareshbhat/indian-moviesimdb"
        print(f"\n🔄 Downloading: {dataset_name}")
        
        kaggle.api.dataset_download_files(
            dataset_name,
            path=str(INDIAN_MOVIES_DIR),
            unzip=True
        )
        
        print("✅ Download complete!")
        return True
        
    except Exception as e:
        print(f"❌ Download failed: {e}")
        print("\n💡 Manual download option:")
        print("   1. Go to: https://www.kaggle.com/datasets/nareshbhat/indian-moviesimdb")
        print("   2. Click 'Download'")
        print(f"   3. Extract to: {INDIAN_MOVIES_DIR}")
        return False

def load_and_analyze_dataset():
    """Load the dataset and show initial analysis"""
    print("\n" + "=" * 60)
    print("📊 Loading and Analyzing Dataset")
    print("=" * 60)
    
    # Find CSV file
    csv_files = list(INDIAN_MOVIES_DIR.glob("*.csv"))
    
    if not csv_files:
        print(f"❌ No CSV file found in {INDIAN_MOVIES_DIR}")
        return None
    
    csv_file = csv_files[0]
    print(f"\n📂 Loading: {csv_file.name}")
    
    # Load dataset
    df = pd.read_csv(csv_file)
    
    print(f"\n✅ Loaded {len(df):,} movies")
    print(f"\nColumns: {', '.join(df.columns.tolist())}")
    
    # Show language distribution
    print("\n🌍 Language Distribution:")
    lang_counts = df['Language'].value_counts().head(10)
    for lang, count in lang_counts.items():
        percentage = (count / len(df)) * 100
        print(f"  - {lang}: {count:,} ({percentage:.1f}%)")
    
    # Show year range
    print(f"\n📅 Year Range: {df['Year'].min()} - {df['Year'].max()}")
    
    return df

def filter_tollywood(df):
    """Filter for Telugu movies (Tollywood)"""
    print("\n" + "=" * 60)
    print("🎬 Filtering Tollywood (Telugu) Movies")
    print("=" * 60)
    
    # Filter for Telugu language
    tollywood = df[df['Language'].str.lower() == 'telugu'].copy()
    
    # Filter for 1990-2019 (dataset ends at 2019)
    tollywood = tollywood[(tollywood['Year'] >= 1990) & (tollywood['Year'] <= 2019)]
    
    print(f"\n✅ Found {len(tollywood):,} Telugu movies (1990-2019)")
    print(f"📅 Year Range: {tollywood['Year'].min()} - {tollywood['Year'].max()}")
    print(f"⭐ Avg Rating: {tollywood['Rating'].mean():.2f}/10")
    
    # Top genres
    if 'Genre' in tollywood.columns:
        print(f"\n🎭 Top Genres:")
        genres = tollywood['Genre'].value_counts().head(5)
        for genre, count in genres.items():
            print(f"  - {genre}: {count}")
    
    # Save
    output_file = TOLLYWOOD_DIR / "tollywood_1990_2019.csv"
    tollywood.to_csv(output_file, index=False)
    print(f"\n💾 Saved to: {output_file}")
    
    return tollywood

def filter_kollywood(df):
    """Filter for Tamil movies (Kollywood)"""
    print("\n" + "=" * 60)
    print("🎬 Filtering Kollywood (Tamil) Movies")
    print("=" * 60)
    
    # Filter for Tamil language
    kollywood = df[df['Language'].str.lower() == 'tamil'].copy()
    
    # Filter for 1990-2019 (dataset ends at 2019)
    kollywood = kollywood[(kollywood['Year'] >= 1990) & (kollywood['Year'] <= 2019)]
    
    print(f"\n✅ Found {len(kollywood):,} Tamil movies (1990-2019)")
    print(f"📅 Year Range: {kollywood['Year'].min()} - {kollywood['Year'].max()}")
    print(f"⭐ Avg Rating: {kollywood['Rating'].mean():.2f}/10")
    
    # Top genres
    if 'Genre' in kollywood.columns:
        print(f"\n🎭 Top Genres:")
        genres = kollywood['Genre'].value_counts().head(5)
        for genre, count in genres.items():
            print(f"  - {genre}: {count}")
    
    # Save
    output_file = KOLLYWOOD_DIR / "kollywood_1990_2019.csv"
    kollywood.to_csv(output_file, index=False)
    print(f"\n💾 Saved to: {output_file}")
    
    return kollywood

def generate_summary_report(tollywood_df, kollywood_df):
    """Generate summary statistics"""
    print("\n" + "=" * 60)
    print("📊 FINAL SUMMARY REPORT")
    print("=" * 60)
    
    summary = {
        "tollywood": {
            "total_movies": len(tollywood_df),
            "year_range": f"{tollywood_df['Year'].min()}-{tollywood_df['Year'].max()}",
            "avg_rating": round(tollywood_df['Rating'].mean(), 2),
            "total_votes": int(tollywood_df['Votes'].sum()) if 'Votes' in tollywood_df.columns else 0
        },
        "kollywood": {
            "total_movies": len(kollywood_df),
            "year_range": f"{kollywood_df['Year'].min()}-{kollywood_df['Year'].max()}",
            "avg_rating": round(kollywood_df['Rating'].mean(), 2),
            "total_votes": int(kollywood_df['Votes'].sum()) if 'Votes' in kollywood_df.columns else 0
        }
    }
    
    print(f"\n🎬 TOLLYWOOD (Telugu):")
    print(f"   Movies: {summary['tollywood']['total_movies']:,}")
    print(f"   Years: {summary['tollywood']['year_range']}")
    print(f"   Avg Rating: {summary['tollywood']['avg_rating']}/10")
    
    print(f"\n🎬 KOLLYWOOD (Tamil):")
    print(f"   Movies: {summary['kollywood']['total_movies']:,}")
    print(f"   Years: {summary['kollywood']['year_range']}")
    print(f"   Avg Rating: {summary['kollywood']['avg_rating']}/10")
    
    print(f"\n📊 COMBINED TOTAL: {summary['tollywood']['total_movies'] + summary['kollywood']['total_movies']:,} movies")
    
    # Save summary
    summary_file = RAW_DATA_DIR / "indian_movies_summary.json"
    with open(summary_file, 'w') as f:
        json.dump(summary, f, indent=2)
    
    print(f"\n💾 Summary saved to: {summary_file}")
    
    return summary

def main():
    """Main execution"""
    print("=" * 60)
    print("🎬 BoxOffice CARTEL - Indian Movies Dataset Processor")
    print("=" * 60)
    
    # Step 1: Check Kaggle setup
    if not check_kaggle_setup():
        print("\n⚠️  Please set up Kaggle API or download manually")
        return
    
    # Step 2: Download dataset
    if not download_dataset():
        print("\n⚠️  Please download the dataset manually")
        return
    
    # Step 3: Load and analyze
    df = load_and_analyze_dataset()
    if df is None:
        return
    
    # Step 4: Filter Tollywood
    tollywood_df = filter_tollywood(df)
    
    # Step 5: Filter Kollywood
    kollywood_df = filter_kollywood(df)
    
    # Step 6: Generate summary
    generate_summary_report(tollywood_df, kollywood_df)
    
    print("\n" + "=" * 60)
    print("✅ Processing Complete!")
    print("=" * 60)
    print("\n📁 Output Files:")
    print(f"   - {TOLLYWOOD_DIR / 'tollywood_1990_2019.csv'}")
    print(f"   - {KOLLYWOOD_DIR / 'kollywood_1990_2019.csv'}")
    print("\n🎉 Ready for Snowflake import!")

if __name__ == "__main__":
    main()
