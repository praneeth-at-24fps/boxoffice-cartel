"""
BoxOffice CARTEL - Master Data Collection Orchestrator
Run all regional data collectors sequentially
"""

import sys
from pathlib import Path
from datetime import datetime
from loguru import logger

# Add tmdb_api to path
sys.path.append(str(Path(__file__).parent / "tmdb_api"))

from tmdb_api.fetch_hollywood import HollywoodDataCollector
from tmdb_api.fetch_tollywood import TollywoodDataCollector
from tmdb_api.fetch_kollywood import KollywoodDataCollector

# Import config
try:
    from tmdb_api.config import TMDB_API_KEY, START_YEAR, END_YEAR
except ImportError:
    from tmdb_api.config_template import TMDB_API_KEY, START_YEAR, END_YEAR
    logger.warning("Using config_template.py - Please create config.py with your API key")


# Configure master logging
logger.add(
    "logs/master_collection_{time}.log",
    rotation="100 MB",
    retention="30 days",
    level="INFO"
)


def print_banner():
    """Print BoxOffice CARTEL banner"""
    banner = """
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║           💰 BoxOffice CARTEL 🎬                        ║
║                                                          ║
║     Controlling the Data. Dominating the Insights.      ║
║                                                          ║
║     Hollywood • Tollywood • Kollywood (1990-2024)       ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
    """
    print(banner)
    logger.info("BoxOffice CARTEL - Master Data Collection Started")


def collect_all_regions():
    """Orchestrate data collection for all three regions"""
    
    print_banner()
    
    # Check API key
    if TMDB_API_KEY == "YOUR_API_KEY_HERE":
        logger.error("❌ Please set your TMDB API key in config.py")
        logger.info("Get your free API key from: https://www.themoviedb.org/settings/api")
        return
    
    start_time = datetime.now()
    logger.info(f"Collection period: {START_YEAR} - {END_YEAR}")
    logger.info(f"Start time: {start_time}")
    
    results = {}
    
    # 1. Collect Hollywood data
    logger.info("\n" + "=" * 60)
    logger.info("PHASE 1: Hollywood (English/US)")
    logger.info("=" * 60)
    try:
        hollywood_collector = HollywoodDataCollector(TMDB_API_KEY)
        hollywood_collector.collect_all_years()
        hollywood_collector.save_complete_dataset()
        results['hollywood'] = hollywood_collector.get_summary_statistics()
        logger.info("✅ Hollywood collection complete")
    except Exception as e:
        logger.error(f"❌ Hollywood collection failed: {str(e)}")
        results['hollywood'] = {'error': str(e)}
    
    # 2. Collect Tollywood data
    logger.info("\n" + "=" * 60)
    logger.info("PHASE 2: Tollywood (Telugu/IN)")
    logger.info("=" * 60)
    try:
        tollywood_collector = TollywoodDataCollector(TMDB_API_KEY)
        tollywood_collector.collect_all_years()
        tollywood_collector.save_complete_dataset()
        results['tollywood'] = tollywood_collector.get_summary_statistics()
        logger.info("✅ Tollywood collection complete")
    except Exception as e:
        logger.error(f"❌ Tollywood collection failed: {str(e)}")
        results['tollywood'] = {'error': str(e)}
    
    # 3. Collect Kollywood data
    logger.info("\n" + "=" * 60)
    logger.info("PHASE 3: Kollywood (Tamil/IN)")
    logger.info("=" * 60)
    try:
        kollywood_collector = KollywoodDataCollector(TMDB_API_KEY)
        kollywood_collector.collect_all_years()
        kollywood_collector.save_complete_dataset()
        results['kollywood'] = kollywood_collector.get_summary_statistics()
        logger.info("✅ Kollywood collection complete")
    except Exception as e:
        logger.error(f"❌ Kollywood collection failed: {str(e)}")
        results['kollywood'] = {'error': str(e)}
    
    # Final summary
    end_time = datetime.now()
    duration = end_time - start_time
    
    logger.info("\n" + "=" * 60)
    logger.info("FINAL SUMMARY - ALL REGIONS")
    logger.info("=" * 60)
    logger.info(f"Total duration: {duration}")
    
    for region, stats in results.items():
        logger.info(f"\n{region.upper()}:")
        if 'error' in stats:
            logger.error(f"  ❌ Failed: {stats['error']}")
        else:
            logger.info(f"  ✅ Movies collected: {stats.get('total_movies', 0)}")
            logger.info(f"  📅 Year range: {stats.get('year_range', 'N/A')}")
            logger.info(f"  ⭐ Avg rating: {stats.get('avg_rating', 0):.2f}")
    
    logger.info("\n" + "=" * 60)
    logger.info("🎬 BoxOffice CARTEL - Data Collection Complete! 💰")
    logger.info("=" * 60)


if __name__ == "__main__":
    collect_all_regions()
