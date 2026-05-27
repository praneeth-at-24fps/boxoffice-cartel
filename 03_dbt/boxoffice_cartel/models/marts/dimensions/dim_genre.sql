{{
    config(
        materialized='table',
        schema='gold'
    )
}}

WITH movies AS (
    SELECT * FROM {{ ref('stg_movies') }}
),

genre_stats AS (
    SELECT 
        primary_genre,
        COUNT(*) AS total_movies,
        AVG(imdb_rating) AS avg_rating,
        SUM(vote_count) AS total_votes
    FROM movies
    WHERE primary_genre IS NOT NULL
    GROUP BY primary_genre
)

SELECT 
    MD5(primary_genre) AS genre_key,
    primary_genre,
    
    -- Genre Category Mapping
    CASE 
        WHEN primary_genre IN ('Action', 'Adventure', 'Thriller', 'Crime', 'War') THEN 'Action & Adventure'
        WHEN primary_genre IN ('Drama', 'Biography', 'History') THEN 'Drama'
        WHEN primary_genre IN ('Comedy', 'Romance', 'Family') THEN 'Comedy & Romance'
        WHEN primary_genre IN ('Horror', 'Mystery') THEN 'Horror & Mystery'
        WHEN primary_genre IN ('Sci-Fi', 'Fantasy') THEN 'Sci-Fi & Fantasy'
        WHEN primary_genre IN ('Documentary', 'News') THEN 'Documentary'
        WHEN primary_genre IN ('Musical', 'Music') THEN 'Musical'
        ELSE 'Other'
    END AS genre_category,
    
    -- Statistics
    total_movies,
    ROUND(avg_rating, 2) AS avg_rating,
    total_votes,
    
    -- Classification
    CASE 
        WHEN total_movies >= 1000 THEN TRUE
        ELSE FALSE
    END AS is_popular_genre,
    
    CURRENT_TIMESTAMP() AS created_at
    
FROM genre_stats
ORDER BY total_movies DESC
