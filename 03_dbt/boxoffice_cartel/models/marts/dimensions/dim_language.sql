{{
    config(
        materialized='table',
        schema='gold'
    )
}}

WITH movies AS (
    SELECT * FROM {{ ref('stg_movies') }}
),

language_stats AS (
    SELECT 
        language,
        language_category,
        COUNT(*) AS total_movies,
        AVG(imdb_rating) AS avg_rating,
        SUM(vote_count) AS total_votes,
        MAX(release_year) AS latest_movie_year,
        MIN(release_year) AS earliest_movie_year
    FROM movies
    GROUP BY language, language_category
)

SELECT 
    MD5(language) AS language_key,
    language AS language_code,
    INITCAP(language) AS language_name,
    language_category,
    
    -- Regional Industry Mapping
    CASE 
        WHEN language = 'hindi' THEN 'Bollywood'
        WHEN language = 'tamil' THEN 'Kollywood'
        WHEN language = 'telugu' THEN 'Tollywood'
        WHEN language = 'malayalam' THEN 'Mollywood'
        WHEN language = 'kannada' THEN 'Sandalwood'
        WHEN language = 'bengali' THEN 'Tollygunge'
        WHEN language = 'marathi' THEN 'Marathi Cinema'
        WHEN language = 'gujarati' THEN 'Gujarati Cinema'
        WHEN language = 'punjabi' THEN 'Pollywood'
        ELSE INITCAP(language) || ' Cinema'
    END AS regional_industry,
    
    -- Statistics
    total_movies,
    ROUND(avg_rating, 2) AS avg_rating,
    total_votes,
    earliest_movie_year,
    latest_movie_year,
    
    -- Classification
    CASE 
        WHEN total_movies >= 5000 THEN TRUE
        ELSE FALSE
    END AS is_major_language,
    
    CURRENT_TIMESTAMP() AS created_at
    
FROM language_stats
ORDER BY total_movies DESC
