{{
    config(
        materialized='table',
        schema='gold'
    )
}}

WITH movies AS (
    SELECT DISTINCT release_year FROM {{ ref('stg_movies') }}
    WHERE release_year IS NOT NULL
),

years AS (
    SELECT 
        release_year AS year,
        FLOOR(release_year / 10) * 10 AS decade,
        CASE 
            WHEN release_year < 1940 THEN 'Silent Era'
            WHEN release_year BETWEEN 1940 AND 1969 THEN 'Golden Age'
            WHEN release_year BETWEEN 1970 AND 1999 THEN 'Modern Era'
            WHEN release_year >= 2000 THEN 'Contemporary'
        END AS era,
        CASE 
            WHEN release_year >= 2020 THEN TRUE
            ELSE FALSE
        END AS is_current_decade
    FROM movies
)

SELECT 
    MD5(year::VARCHAR) AS time_key,
    year,
    decade,
    era,
    is_current_decade,
    
    -- Era boundaries
    CASE 
        WHEN era = 'Silent Era' THEN 1913
        WHEN era = 'Golden Age' THEN 1940
        WHEN era = 'Modern Era' THEN 1970
        WHEN era = 'Contemporary' THEN 2000
    END AS era_start_year,
    
    CASE 
        WHEN era = 'Silent Era' THEN 1939
        WHEN era = 'Golden Age' THEN 1969
        WHEN era = 'Modern Era' THEN 1999
        WHEN era = 'Contemporary' THEN 2024
    END AS era_end_year,
    
    CURRENT_TIMESTAMP() AS created_at
    
FROM years
ORDER BY year
