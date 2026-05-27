"""
BoxOffice CARTEL - Data Validator
Comprehensive data validation and quality checks
"""

from typing import Dict, List, Optional, Any
from datetime import datetime
from loguru import logger
from pydantic import BaseModel, Field, validator
from enum import Enum


class MovieStatus(str, Enum):
    """Valid movie status values"""
    RELEASED = "Released"
    POST_PRODUCTION = "Post Production"
    IN_PRODUCTION = "In Production"
    PLANNED = "Planned"
    RUMORED = "Rumored"
    CANCELED = "Canceled"


class MovieSchema(BaseModel):
    """Pydantic model for movie data validation"""
    
    # Required fields
    movie_id: int = Field(..., gt=0, description="TMDB movie ID")
    title: str = Field(..., min_length=1, description="Movie title")
    original_language: str = Field(..., min_length=2, max_length=2, description="ISO 639-1 language code")
    
    # Optional but important fields
    original_title: Optional[str] = None
    release_date: Optional[str] = None
    runtime: Optional[int] = Field(None, ge=0, le=600, description="Runtime in minutes")
    budget: Optional[int] = Field(0, ge=0, description="Budget in USD")
    revenue: Optional[int] = Field(0, ge=0, description="Revenue in USD")
    vote_average: Optional[float] = Field(None, ge=0, le=10, description="Average rating")
    vote_count: Optional[int] = Field(0, ge=0, description="Number of votes")
    popularity: Optional[float] = Field(None, ge=0, description="Popularity score")
    overview: Optional[str] = None
    tagline: Optional[str] = None
    status: Optional[MovieStatus] = None
    adult: bool = False
    
    # Lists
    genres: List[str] = Field(default_factory=list)
    genre_ids: List[int] = Field(default_factory=list)
    production_companies: List[str] = Field(default_factory=list)
    production_countries: List[str] = Field(default_factory=list)
    spoken_languages: List[str] = Field(default_factory=list)
    
    # Credits
    cast: List[Dict[str, str]] = Field(default_factory=list)
    directors: List[str] = Field(default_factory=list)
    producers: List[str] = Field(default_factory=list)
    
    # Additional
    homepage: Optional[str] = None
    imdb_id: Optional[str] = None
    poster_path: Optional[str] = None
    backdrop_path: Optional[str] = None
    
    @validator('release_date')
    def validate_release_date(cls, v):
        """Validate release date format and range"""
        if v:
            try:
                date = datetime.strptime(v, '%Y-%m-%d')
                if date.year < 1890 or date.year > 2030:
                    raise ValueError(f"Invalid year: {date.year}")
            except ValueError as e:
                logger.warning(f"Invalid release date: {v} - {str(e)}")
                return None
        return v
    
    @validator('original_language')
    def validate_language(cls, v):
        """Validate language code"""
        valid_languages = ['en', 'te', 'ta', 'hi', 'ml', 'kn', 'es', 'fr', 'de', 'ja', 'ko', 'zh']
        if v and v not in valid_languages:
            logger.warning(f"Unexpected language code: {v}")
        return v
    
    class Config:
        use_enum_values = True


class DataValidator:
    """Data validation and quality checks"""
    
    def __init__(self):
        self.validation_errors = []
        self.validation_warnings = []
        self.stats = {
            'total_records': 0,
            'valid_records': 0,
            'invalid_records': 0,
            'warnings': 0
        }
    
    def validate_movie(self, movie_data: Dict) -> Optional[Dict]:
        """Validate a single movie record"""
        self.stats['total_records'] += 1
        
        try:
            # Validate using Pydantic schema
            validated_movie = MovieSchema(**movie_data)
            
            # Additional business logic validation
            self._check_data_quality(validated_movie.dict())
            
            self.stats['valid_records'] += 1
            return validated_movie.dict()
            
        except Exception as e:
            self.stats['invalid_records'] += 1
            error_msg = f"Validation failed for movie {movie_data.get('movie_id', 'unknown')}: {str(e)}"
            self.validation_errors.append(error_msg)
            logger.error(error_msg)
            return None
    
    def _check_data_quality(self, movie: Dict):
        """Additional data quality checks"""
        
        # Check for missing critical data
        if not movie.get('release_date'):
            self._add_warning(movie['movie_id'], "Missing release date")
        
        if not movie.get('genres'):
            self._add_warning(movie['movie_id'], "No genres specified")
        
        if movie.get('vote_count', 0) < 10:
            self._add_warning(movie['movie_id'], f"Low vote count: {movie.get('vote_count')}")
        
        # Check for data inconsistencies
        if movie.get('budget', 0) > 0 and movie.get('revenue', 0) > 0:
            if movie['revenue'] < movie['budget'] * 0.01:  # Revenue < 1% of budget
                self._add_warning(movie['movie_id'], "Suspiciously low revenue compared to budget")
        
        # Check runtime
        if movie.get('runtime'):
            if movie['runtime'] < 40:
                self._add_warning(movie['movie_id'], f"Unusually short runtime: {movie['runtime']} min")
            elif movie['runtime'] > 300:
                self._add_warning(movie['movie_id'], f"Unusually long runtime: {movie['runtime']} min")
    
    def _add_warning(self, movie_id: int, message: str):
        """Add a validation warning"""
        self.stats['warnings'] += 1
        warning_msg = f"Movie {movie_id}: {message}"
        self.validation_warnings.append(warning_msg)
        logger.warning(warning_msg)
    
    def validate_batch(self, movies: List[Dict]) -> List[Dict]:
        """Validate a batch of movies"""
        logger.info(f"Validating batch of {len(movies)} movies...")
        
        valid_movies = []
        for movie in movies:
            validated = self.validate_movie(movie)
            if validated:
                valid_movies.append(validated)
        
        logger.info(f"Validation complete: {len(valid_movies)}/{len(movies)} valid")
        return valid_movies
    
    def get_validation_report(self) -> Dict:
        """Generate validation report"""
        return {
            'statistics': self.stats,
            'success_rate': (self.stats['valid_records'] / self.stats['total_records'] * 100) 
                           if self.stats['total_records'] > 0 else 0,
            'errors': self.validation_errors,
            'warnings': self.validation_warnings[:50]  # Limit to first 50 warnings
        }
    
    def reset_stats(self):
        """Reset validation statistics"""
        self.validation_errors = []
        self.validation_warnings = []
        self.stats = {
            'total_records': 0,
            'valid_records': 0,
            'invalid_records': 0,
            'warnings': 0
        }


def check_regional_compliance(movie: Dict, expected_language: str, expected_region: str) -> bool:
    """Check if movie matches regional criteria"""
    
    language_match = movie.get('original_language') == expected_language
    region_match = expected_region in movie.get('production_countries', [])
    
    if not language_match:
        logger.warning(f"Movie {movie.get('movie_id')} language mismatch: "
                      f"expected {expected_language}, got {movie.get('original_language')}")
    
    if not region_match:
        logger.debug(f"Movie {movie.get('movie_id')} region mismatch: "
                    f"expected {expected_region}, got {movie.get('production_countries')}")
    
    return language_match


def deduplicate_movies(movies: List[Dict]) -> List[Dict]:
    """Remove duplicate movies based on movie_id"""
    seen_ids = set()
    unique_movies = []
    
    for movie in movies:
        movie_id = movie.get('movie_id')
        if movie_id and movie_id not in seen_ids:
            seen_ids.add(movie_id)
            unique_movies.append(movie)
        else:
            logger.debug(f"Duplicate movie found: {movie_id}")
    
    logger.info(f"Deduplication: {len(movies)} -> {len(unique_movies)} unique movies")
    return unique_movies
