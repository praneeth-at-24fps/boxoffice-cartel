"""
BoxOffice CARTEL - TMDB API Configuration

Get your free API key from: https://www.themoviedb.org/settings/api

Instructions:
1. Sign up for a TMDB account
2. Go to Settings > API
3. Request an API key (free)
4. Copy your API key below
"""

# TMDB API Configuration
TMDB_API_KEY = "1df567a253e752367290f2ccae3f1420"  # Replace with your actual API key
TMDB_BASE_URL = "https://api.themoviedb.org/3"

# Regional Configuration
REGIONS = {
    "hollywood": {
        "language": "en",
        "region": "US",
        "name": "Hollywood"
    },
    "tollywood": {
        "language": "te",
        "region": "IN",
        "name": "Tollywood"
    },
    "kollywood": {
        "language": "ta",
        "region": "IN",
        "name": "Kollywood"
    }
}

# Date Range
START_YEAR = 1990
END_YEAR = 2024

# API Rate Limiting
REQUESTS_PER_SECOND = 4  # TMDB allows ~40 requests per 10 seconds
BATCH_SIZE = 20  # Number of movies to fetch per batch

# Data Collection Settings
MAX_PAGES_PER_YEAR = 50  # Maximum pages to fetch per year
MIN_VOTE_COUNT = 10  # Minimum votes for a movie to be included

# File Paths
RAW_DATA_DIR = "../raw_data"
HOLLYWOOD_DIR = f"{RAW_DATA_DIR}/hollywood"
TOLLYWOOD_DIR = f"{RAW_DATA_DIR}/tollywood"
KOLLYWOOD_DIR = f"{RAW_DATA_DIR}/kollywood"

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = "tmdb_collection.log"