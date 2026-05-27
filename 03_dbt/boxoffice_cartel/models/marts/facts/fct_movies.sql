{{
    config(
        materialized='table',
        schema='gold'
    )
}}

WITH movies AS (
    SELECT * FROM {{ ref('stg_movies') }}
),

-- Deduplicate movies by movie_id (keep most recent/complete record)
deduped_movies AS (
    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY movie_id 
            ORDER BY 
                is_complete DESC,  -- Prefer complete records
                has_rating DESC,   -- Prefer records with ratings
                has_votes DESC,    -- Prefer records with votes
                transformed_at DESC -- Prefer most recent
        ) AS row_num
    FROM movies
),

dim_language AS (
    SELECT * FROM {{ ref('dim_language') }}
),

dim_genre AS (
    SELECT * FROM {{ ref('dim_genre') }}
),

dim_time AS (
    SELECT * FROM {{ ref('dim_time') }}
),

dim_rating AS (
    SELECT * FROM {{ ref('dim_rating') }}
),

dim_popularity AS (
    SELECT * FROM {{ ref('dim_popularity') }}
)

SELECT 
    -- Surrogate Key
    MD5(m.movie_id) AS movie_key,
    
    -- Business Key
    m.movie_id,
    m.movie_name,
    
    -- Foreign Keys to Dimensions
    l.language_key,
    g.genre_key,
    t.time_key,
    r.rating_key,
    p.popularity_key,
    
    -- Measures (Facts)
    m.imdb_rating,
    m.vote_count,
    m.duration_minutes,
    m.release_year,
    
    -- Additional Attributes
    m.genre AS full_genre,
    m.primary_genre,
    m.language,
    
    -- Data Quality Flags
    m.is_complete,
    m.has_rating,
    m.has_votes,
    
    -- Metadata
    m.loaded_at,
    m.transformed_at,
    CURRENT_TIMESTAMP() AS created_at

FROM deduped_movies m

-- Join to dimensions to get foreign keys
LEFT JOIN dim_language l 
    ON m.language = l.language_code
    
LEFT JOIN dim_genre g 
    ON m.primary_genre = g.primary_genre
    
LEFT JOIN dim_time t 
    ON m.release_year = t.year
    
LEFT JOIN dim_rating r 
    ON m.rating_category = r.rating_category
    
LEFT JOIN dim_popularity p 
    ON m.popularity_tier = p.popularity_tier

WHERE m.movie_id IS NOT NULL
  AND m.row_num = 1  -- Keep only the best record per movie_id
