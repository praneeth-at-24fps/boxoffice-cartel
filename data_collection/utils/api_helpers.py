"""
BoxOffice CARTEL - API Helper Functions
Utilities for TMDB API interaction
"""

import requests
import time
from typing import Dict, List, Optional
from loguru import logger
import json


class TMDBAPIClient:
    """TMDB API Client with rate limiting and error handling"""
    
    def __init__(self, api_key: str, base_url: str = "https://api.themoviedb.org/3"):
        self.api_key = api_key
        self.base_url = base_url
        self.session = requests.Session()
        self.last_request_time = 0
        self.min_request_interval = 0.25  # 4 requests per second
        
    def _rate_limit(self):
        """Implement rate limiting"""
        elapsed = time.time() - self.last_request_time
        if elapsed < self.min_request_interval:
            time.sleep(self.min_request_interval - elapsed)
        self.last_request_time = time.time()
    
    def _make_request(self, endpoint: str, params: Dict = None) -> Optional[Dict]:
        """Make API request with error handling"""
        self._rate_limit()
        
        url = f"{self.base_url}/{endpoint}"
        params = params or {}
        params['api_key'] = self.api_key
        
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {endpoint} - {str(e)}")
            return None
    
    def discover_movies(self, 
                       language: str,
                       region: str,
                       year: int,
                       page: int = 1) -> Optional[Dict]:
        """Discover movies by region and year"""
        params = {
            'language': language,
            'region': region,
            'primary_release_year': year,
            'page': page,
            'sort_by': 'popularity.desc',
            'include_adult': False
        }
        
        logger.info(f"Fetching movies: {region}/{language} - Year {year}, Page {page}")
        return self._make_request('discover/movie', params)
    
    def get_movie_details(self, movie_id: int) -> Optional[Dict]:
        """Get detailed information for a specific movie"""
        logger.debug(f"Fetching details for movie ID: {movie_id}")
        return self._make_request(f'movie/{movie_id}')
    
    def get_movie_credits(self, movie_id: int) -> Optional[Dict]:
        """Get cast and crew information"""
        logger.debug(f"Fetching credits for movie ID: {movie_id}")
        return self._make_request(f'movie/{movie_id}/credits')
    
    def get_movie_keywords(self, movie_id: int) -> Optional[Dict]:
        """Get keywords/tags for a movie"""
        logger.debug(f"Fetching keywords for movie ID: {movie_id}")
        return self._make_request(f'movie/{movie_id}/keywords')
    
    def search_movies(self, query: str, year: Optional[int] = None) -> Optional[Dict]:
        """Search for movies by title"""
        params = {'query': query}
        if year:
            params['year'] = year
        
        logger.info(f"Searching for: {query}")
        return self._make_request('search/movie', params)


def save_to_json(data: Dict, filepath: str):
    """Save data to JSON file"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        logger.info(f"Data saved to: {filepath}")
    except Exception as e:
        logger.error(f"Failed to save data: {str(e)}")


def load_from_json(filepath: str) -> Optional[Dict]:
    """Load data from JSON file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        logger.error(f"Failed to load data: {str(e)}")
        return None


def extract_movie_data(movie: Dict, credits: Optional[Dict] = None) -> Dict:
    """Extract and flatten movie data"""
    
    # Basic movie information
    movie_data = {
        'movie_id': movie.get('id'),
        'title': movie.get('title'),
        'original_title': movie.get('original_title'),
        'original_language': movie.get('original_language'),
        'release_date': movie.get('release_date'),
        'runtime': movie.get('runtime'),
        'budget': movie.get('budget', 0),
        'revenue': movie.get('revenue', 0),
        'vote_average': movie.get('vote_average'),
        'vote_count': movie.get('vote_count'),
        'popularity': movie.get('popularity'),
        'overview': movie.get('overview'),
        'tagline': movie.get('tagline'),
        'status': movie.get('status'),
        'adult': movie.get('adult', False),
        
        # Genres
        'genres': [g['name'] for g in movie.get('genres', [])],
        'genre_ids': [g['id'] for g in movie.get('genres', [])],
        
        # Production
        'production_companies': [pc['name'] for pc in movie.get('production_companies', [])],
        'production_countries': [pc['iso_3166_1'] for pc in movie.get('production_countries', [])],
        'spoken_languages': [sl['iso_639_1'] for sl in movie.get('spoken_languages', [])],
        
        # Additional
        'homepage': movie.get('homepage'),
        'imdb_id': movie.get('imdb_id'),
        'poster_path': movie.get('poster_path'),
        'backdrop_path': movie.get('backdrop_path'),
    }
    
    # Add credits if available
    if credits:
        # Top 5 cast members
        cast = credits.get('cast', [])[:5]
        movie_data['cast'] = [{'name': c['name'], 'character': c['character']} for c in cast]
        
        # Director(s)
        crew = credits.get('crew', [])
        directors = [c['name'] for c in crew if c['job'] == 'Director']
        movie_data['directors'] = directors
        
        # Producers
        producers = [c['name'] for c in crew if c['job'] == 'Producer'][:3]
        movie_data['producers'] = producers
    
    return movie_data


def calculate_roi(budget: float, revenue: float) -> Optional[float]:
    """Calculate Return on Investment"""
    if budget > 0:
        return ((revenue - budget) / budget) * 100
    return None


def format_currency(amount: float) -> str:
    """Format currency for display"""
    if amount >= 1_000_000_000:
        return f"${amount / 1_000_000_000:.2f}B"
    elif amount >= 1_000_000:
        return f"${amount / 1_000_000:.2f}M"
    elif amount >= 1_000:
        return f"${amount / 1_000:.2f}K"
    else:
        return f"${amount:.2f}"
