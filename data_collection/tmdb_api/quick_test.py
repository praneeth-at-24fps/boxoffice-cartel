"""
BoxOffice CARTEL - Simple Quick Test
Collect Hollywood movies for 2023-2024 (2 years) to test the system
Run this from the tmdb_api directory
"""

import sys
from pathlib import Path
from fetch_hollywood import HollywoodDataCollector
from config import TMDB_API_KEY

def main():
    """Quick test - collect 2 years of Hollywood data"""
    
    print("=" * 60)
    print("🎬 BoxOffice CARTEL - Quick Test (2023-2024)")
    print("=" * 60)
    print("\nThis will collect Hollywood movies from 2023-2024")
    print("Estimated time: 2-5 minutes")
    print("=" * 60)
    
    # Check API key
    if TMDB_API_KEY == "YOUR_API_KEY_HERE":
        print("❌ ERROR: API key not set in config.py")
        return
    
    # Initialize collector
    print("\n🔄 Initializing collector...")
    collector = HollywoodDataCollector(TMDB_API_KEY)
    
    # Collect data for 2023-2024 only
    print("\n🚀 Starting data collection...\n")
    collector.collect_all_years(start_year=2023, end_year=2024)
    
    # Save complete dataset
    print("\n💾 Saving data...")
    collector.save_complete_dataset()
    
    # Print summary
    stats = collector.get_summary_statistics()
    print("\n" + "=" * 60)
    print("📊 COLLECTION SUMMARY")
    print("=" * 60)
    print(f"Total Movies: {stats.get('total_movies', 0)}")
    print(f"Year Range: {stats.get('year_range', 'N/A')}")
    print(f"Avg Rating: {stats.get('avg_rating', 0):.2f}/10")
    print(f"Total Budget: ${stats.get('total_budget', 0):,.0f}")
    print(f"Total Revenue: ${stats.get('total_revenue', 0):,.0f}")
    
    if stats.get('top_genres'):
        print(f"\nTop 5 Genres:")
        for genre, count in list(stats['top_genres'].items())[:5]:
            print(f"  - {genre}: {count} movies")
    
    print("\n" + "=" * 60)
    print("✅ Quick test complete!")
    print("=" * 60)
    print("\n📁 Check your data in:")
    print("   ../../raw_data/hollywood/hollywood_complete.csv")
    print("   ../../raw_data/hollywood/hollywood_complete.json")
    print("\n🎉 Ready for full collection or next steps!")


if __name__ == "__main__":
    main()
