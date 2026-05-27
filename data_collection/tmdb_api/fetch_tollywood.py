"""
BoxOffice CARTEL - Tollywood Data Collection
Fetch movie data for Tollywood (Telugu/IN) from TMDB API
"""

import os
import sys
import pandas as pd
from pathlib import Path
from datetime import datetime
from loguru import logger
from tqdm import tqdm
from typing import Dict, List

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from utils.api_helpers import TMDBAPIClient, extract_movie_data, save_to_json
from utils.data_validator import DataValidator, check_regional_compliance, deduplicate_movies

# Import config
try:
    from config import *
except ImportError:
    from config_template import *
    logger.warning("Using config_template.py - Please create config.py with your API key")


# Configure logging
logger.add(
    "logs/tollywood_collection_{time}.log",
    rotation="100 MB",
    retention="30 days",
    level="INFO"
)


class TollywoodDataCollector:
    """Collect Tollywood (Telugu) movie data from TMDB"""
    
    def __init__(self, api_key: str):
        self.client = TMDBAPIClient(api_key)
        self.validator = DataValidator()
        self.region_config = REGIONS['tollywood']
        self.all_movies = []
        
        # Create output directory
        self.output_dir = Path(TOLLYWOOD_DIR)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info("Tollywood Data Collector initialized")
        logger.info(f"Output directory: {self.output_dir}")
    
    def fetch_movies_for_year(self, year: int) -> List[Dict]:
        """Fetch all Telugu movies for a specific year"""
        logger.info(f"Fetching Tollywood movies for {year}")
        
        movies = []
        page = 1
        total_pages = 1
        
        with tqdm(desc=f"Year {year}", unit="page") as pbar:
            while page <= min(total_pages, MAX_PAGES_PER_YEAR):
                # Discover movies
                response = self.client.discover_movies(
                    language=self.region_config['language'],
                    region=self.region_config['region'],
                    year=year,
                    page=page
                )
                
                if not response:
                    logger.error(f"Failed to fetch page {page} for year {year}")
                    break
                
                total_pages = response.get('total_pages', 1)
                results = response.get('results', [])
                
                # Process each movie
                for movie in results:
                    # Filter by vote count
                    if movie.get('vote_count', 0) < MIN_VOTE_COUNT:
                        continue
                    
                    # Get detailed information
                    movie_id = movie['id']
                    details = self.client.get_movie_details(movie_id)
                    credits = self.client.get_movie_credits(movie_id)
                    
                    if details:
                        # Extract and validate
                        movie_data = extract_movie_data(details, credits)
                        
                        # Check regional compliance (Telugu language)
                        if check_regional_compliance(
                            movie_data,
                            self.region_config['language'],
                            self.region_config['region']
                        ):
                            movies.append(movie_data)
                
                pbar.update(1)
                pbar.set_postfix({'movies': len(movies), 'pages': f"{page}/{total_pages}"})
                page += 1
        
        logger.info(f"Collected {len(movies)} Telugu movies for {year}")
        return movies
    
    def collect_all_years(self, start_year: int = START_YEAR, end_year: int = END_YEAR):
        """Collect movies for all years in range"""
        logger.info(f"Starting Tollywood collection: {start_year} to {end_year}")
        
        for year in range(start_year, end_year + 1):
            try:
                movies = self.fetch_movies_for_year(year)
                
                # Validate movies
                validated_movies = self.validator.validate_batch(movies)
                self.all_movies.extend(validated_movies)
                
                # Save yearly data
                if validated_movies:
                    self.save_yearly_data(validated_movies, year)
                
                logger.info(f"Year {year} complete: {len(validated_movies)} valid movies")
                
            except Exception as e:
                logger.error(f"Error collecting year {year}: {str(e)}")
                continue
        
        logger.info(f"Tollywood collection complete: {len(self.all_movies)} total movies")
    
    def save_yearly_data(self, movies: List[Dict], year: int):
        """Save movies for a specific year"""
        filepath = self.output_dir / f"tollywood_{year}.json"
        save_to_json({'year': year, 'count': len(movies), 'movies': movies}, str(filepath))
    
    def save_complete_dataset(self):
        """Save complete dataset as CSV and JSON"""
        if not self.all_movies:
            logger.warning("No movies to save")
            return
        
        # Remove duplicates
        unique_movies = deduplicate_movies(self.all_movies)
        
        # Save as JSON
        json_path = self.output_dir / "tollywood_complete.json"
        save_to_json({
            'region': 'Tollywood',
            'language': 'te',
            'total_movies': len(unique_movies),
            'collection_date': datetime.now().isoformat(),
            'movies': unique_movies
        }, str(json_path))
        
        # Save as CSV
        csv_path = self.output_dir / "tollywood_complete.csv"
        df = pd.DataFrame(unique_movies)
        df.to_csv(csv_path, index=False, encoding='utf-8')
        logger.info(f"CSV saved: {csv_path}")
        
        # Generate validation report
        report = self.validator.get_validation_report()
        report_path = self.output_dir / "validation_report.json"
        save_to_json(report, str(report_path))
        
        logger.info(f"Dataset saved: {len(unique_movies)} Telugu movies")
        logger.info(f"Validation success rate: {report['success_rate']:.2f}%")
    
    def get_summary_statistics(self) -> Dict:
        """Generate summary statistics"""
        if not self.all_movies:
            return {}
        
        df = pd.DataFrame(self.all_movies)
        
        stats = {
            'total_movies': len(df),
            'year_range': f"{df['release_date'].min()[:4]} - {df['release_date'].max()[:4]}",
            'total_budget': df['budget'].sum(),
            'total_revenue': df['revenue'].sum(),
            'avg_rating': df['vote_average'].mean(),
            'top_genres': df['genres'].explode().value_counts().head(10).to_dict() if len(df) > 0 else {},
            'movies_per_year': df.groupby(df['release_date'].str[:4]).size().to_dict() if len(df) > 0 else {}
        }
        
        return stats


def main():
    """Main execution function"""
    
    # Check for API key
    if TMDB_API_KEY == "YOUR_API_KEY_HERE":
        logger.error("Please set your TMDB API key in config.py")
        logger.info("Get your free API key from: https://www.themoviedb.org/settings/api")
        return
    
    # Initialize collector
    collector = TollywoodDataCollector(TMDB_API_KEY)
    
    # Collect data
    logger.info("=" * 60)
    logger.info("BoxOffice CARTEL - Tollywood Data Collection")
    logger.info("=" * 60)
    
    collector.collect_all_years()
    
    # Save complete dataset
    collector.save_complete_dataset()
    
    # Print summary
    stats = collector.get_summary_statistics()
    logger.info("\n" + "=" * 60)
    logger.info("COLLECTION SUMMARY - TOLLYWOOD")
    logger.info("=" * 60)
    for key, value in stats.items():
        logger.info(f"{key}: {value}")
    
    logger.info("\n🎬 Tollywood data collection complete! 💰")


if __name__ == "__main__":
    main()
