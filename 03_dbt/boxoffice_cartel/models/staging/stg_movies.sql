{{
    config(
        materialized='table',
        schema='silver'
    )
}}

WITH source AS (
    SELECT * FROM {{ source('bronze', 'indian_movies_raw') }}
),

cleaned AS (
    SELECT 
        -- Primary Key
        ID AS movie_id,
        
        -- Movie Details
        TRIM(MOVIE_NAME) AS movie_name,
        
        -- Clean YEAR: Extract numeric year from text like "2018 Video"
        TRY_CAST(
            REGEXP_SUBSTR(YEAR, '[0-9]{4}')
        AS INTEGER) AS release_year,
        
        -- Clean DURATION: Extract numeric minutes from "134 min"
        TRY_CAST(
            REGEXP_SUBSTR(TIMING_MIN, '[0-9]+')
        AS INTEGER) AS duration_minutes,
        
        -- Clean RATING: Convert to FLOAT, handle "-" and NULL
        CASE 
            WHEN RATING = '-' OR RATING IS NULL OR TRIM(RATING) = '' THEN NULL
            ELSE TRY_CAST(RATING AS FLOAT)
        END AS imdb_rating,
        
        -- Clean VOTES: Remove commas, convert to INTEGER
        CASE 
            WHEN VOTES = '-' OR VOTES IS NULL OR TRIM(VOTES) = '' THEN NULL
            ELSE TRY_CAST(REPLACE(VOTES, ',', '') AS INTEGER)
        END AS vote_count,
        
        -- Clean GENRE: Trim whitespace
        TRIM(GENRE) AS genre,
        
        -- Extract primary genre (first one before comma)
        TRIM(SPLIT_PART(GENRE, ',', 1)) AS primary_genre,
        
        -- Clean LANGUAGE: Lowercase and trim
        LOWER(TRIM(LANGUAGE)) AS language,
        
        -- Derived Fields: Decade
        FLOOR(TRY_CAST(REGEXP_SUBSTR(YEAR, '[0-9]{4}') AS INTEGER) / 10) * 10 AS decade,
        
        -- Derived Fields: Era
        CASE 
            WHEN TRY_CAST(REGEXP_SUBSTR(YEAR, '[0-9]{4}') AS INTEGER) < 1940 THEN 'Silent Era'
            WHEN TRY_CAST(REGEXP_SUBSTR(YEAR, '[0-9]{4}') AS INTEGER) BETWEEN 1940 AND 1969 THEN 'Golden Age'
            WHEN TRY_CAST(REGEXP_SUBSTR(YEAR, '[0-9]{4}') AS INTEGER) BETWEEN 1970 AND 1999 THEN 'Modern Era'
            WHEN TRY_CAST(REGEXP_SUBSTR(YEAR, '[0-9]{4}') AS INTEGER) >= 2000 THEN 'Contemporary'
            ELSE 'Unknown'
        END AS era,
        
        -- Derived Fields: Duration Category
        CASE 
            WHEN TRY_CAST(REGEXP_SUBSTR(TIMING_MIN, '[0-9]+') AS INTEGER) < 60 THEN 'Short'
            WHEN TRY_CAST(REGEXP_SUBSTR(TIMING_MIN, '[0-9]+') AS INTEGER) BETWEEN 60 AND 120 THEN 'Medium'
            WHEN TRY_CAST(REGEXP_SUBSTR(TIMING_MIN, '[0-9]+') AS INTEGER) BETWEEN 121 AND 180 THEN 'Long'
            WHEN TRY_CAST(REGEXP_SUBSTR(TIMING_MIN, '[0-9]+') AS INTEGER) > 180 THEN 'Epic'
            ELSE 'Unknown'
        END AS duration_category,
        
        -- Derived Fields: Rating Category
        CASE 
            WHEN TRY_CAST(RATING AS FLOAT) >= 8.0 THEN 'Excellent'
            WHEN TRY_CAST(RATING AS FLOAT) >= 6.0 THEN 'Good'
            WHEN TRY_CAST(RATING AS FLOAT) >= 4.0 THEN 'Average'
            WHEN TRY_CAST(RATING AS FLOAT) < 4.0 THEN 'Poor'
            ELSE 'Not Rated'
        END AS rating_category,
        
        -- Derived Fields: Popularity Tier
        CASE 
            WHEN TRY_CAST(REPLACE(VOTES, ',', '') AS INTEGER) >= 10000 THEN 'Very High'
            WHEN TRY_CAST(REPLACE(VOTES, ',', '') AS INTEGER) >= 1000 THEN 'High'
            WHEN TRY_CAST(REPLACE(VOTES, ',', '') AS INTEGER) >= 100 THEN 'Medium'
            WHEN TRY_CAST(REPLACE(VOTES, ',', '') AS INTEGER) > 0 THEN 'Low'
            ELSE 'No Data'
        END AS popularity_tier,
        
        -- Derived Fields: Language Category
        CASE 
            WHEN LOWER(TRIM(LANGUAGE)) IN ('hindi', 'urdu', 'punjabi', 'haryanvi') THEN 'North Indian'
            WHEN LOWER(TRIM(LANGUAGE)) IN ('tamil', 'telugu', 'malayalam', 'kannada') THEN 'South Indian'
            WHEN LOWER(TRIM(LANGUAGE)) IN ('bengali', 'assamese', 'odia') THEN 'East Indian'
            WHEN LOWER(TRIM(LANGUAGE)) IN ('marathi', 'gujarati', 'konkani') THEN 'West Indian'
            ELSE 'Other'
        END AS language_category,
        
        -- Data Quality Flags
        CASE 
            WHEN ID IS NOT NULL 
                AND MOVIE_NAME IS NOT NULL 
                AND LANGUAGE IS NOT NULL 
            THEN TRUE 
            ELSE FALSE 
        END AS is_complete,
        
        CASE 
            WHEN RATING IS NOT NULL AND RATING != '-' AND TRIM(RATING) != '' 
            THEN TRUE 
            ELSE FALSE 
        END AS has_rating,
        
        CASE 
            WHEN VOTES IS NOT NULL AND VOTES != '-' AND TRIM(VOTES) != '' 
            THEN TRUE 
            ELSE FALSE 
        END AS has_votes,
        
        -- Metadata
        _LOADED_AT AS loaded_at,
        _SOURCE_FILE AS source_file,
        CURRENT_TIMESTAMP() AS transformed_at
        
    FROM source
    WHERE ID IS NOT NULL  -- Remove rows without ID
)

SELECT * FROM cleaned
WHERE release_year BETWEEN 1900 AND 2030  -- Data quality filter
  AND movie_id IS NOT NULL
