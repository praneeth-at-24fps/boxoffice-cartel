"""
Quick test script to verify TMDB API key is working
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent))

try:
    from tmdb_api.config import TMDB_API_KEY
    from utils.api_helpers import TMDBAPIClient
    
    print("=" * 60)
    print("🎬 BoxOffice CARTEL - API Key Test")
    print("=" * 60)
    
    # Check if API key is set
    if TMDB_API_KEY == "YOUR_API_KEY_HERE":
        print("❌ ERROR: API key not set in config.py")
        sys.exit(1)
    
    print(f"✅ API Key found: {TMDB_API_KEY[:10]}...")
    
    # Initialize client
    print("\n🔄 Testing API connection...")
    client = TMDBAPIClient(TMDB_API_KEY)
    
    # Test with a simple search
    result = client.search_movies("The Matrix", year=1999)
    
    if result and result.get('results'):
        movie = result['results'][0]
        print(f"\n✅ API Connection Successful!")
        print(f"\nTest Query: 'The Matrix' (1999)")
        print(f"  - Found: {movie.get('title')}")
        print(f"  - Release: {movie.get('release_date')}")
        print(f"  - Rating: {movie.get('vote_average')}/10")
        print(f"  - Movie ID: {movie.get('id')}")
        
        print("\n" + "=" * 60)
        print("🎉 SUCCESS! Your API key is working!")
        print("=" * 60)
        print("\n✅ You're ready to start collecting movie data!")
        
    else:
        print("\n❌ API test failed - no results returned")
        print("Please check your API key and internet connection")
        sys.exit(1)
        
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("\nMake sure you've created config.py with your API key")
    sys.exit(1)
    
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
