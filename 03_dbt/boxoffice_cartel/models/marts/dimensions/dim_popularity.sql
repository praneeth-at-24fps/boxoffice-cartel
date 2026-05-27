{{
    config(
        materialized='table',
        schema='gold'
    )
}}

SELECT 
    MD5(popularity_tier) AS popularity_key,
    popularity_tier,
    
    -- Vote count ranges
    CASE 
        WHEN popularity_tier = 'Low' THEN 1
        WHEN popularity_tier = 'Medium' THEN 100
        WHEN popularity_tier = 'High' THEN 1000
        WHEN popularity_tier = 'Very High' THEN 10000
        ELSE NULL
    END AS vote_count_min,
    
    CASE 
        WHEN popularity_tier = 'Low' THEN 99
        WHEN popularity_tier = 'Medium' THEN 999
        WHEN popularity_tier = 'High' THEN 9999
        WHEN popularity_tier = 'Very High' THEN 999999
        ELSE NULL
    END AS vote_count_max,
    
    -- Engagement level
    CASE 
        WHEN popularity_tier = 'Low' THEN 'Niche'
        WHEN popularity_tier = 'Medium' THEN 'Moderate'
        WHEN popularity_tier = 'High' THEN 'Popular'
        WHEN popularity_tier = 'Very High' THEN 'Blockbuster'
        ELSE 'Unknown'
    END AS engagement_level,
    
    CASE 
        WHEN popularity_tier = 'Very High' THEN TRUE
        ELSE FALSE
    END AS is_highly_popular,
    
    CURRENT_TIMESTAMP() AS created_at

FROM (
    SELECT 'Low' AS popularity_tier
    UNION ALL SELECT 'Medium'
    UNION ALL SELECT 'High'
    UNION ALL SELECT 'Very High'
    UNION ALL SELECT 'No Data'
)
ORDER BY 
    CASE popularity_tier
        WHEN 'Very High' THEN 1
        WHEN 'High' THEN 2
        WHEN 'Medium' THEN 3
        WHEN 'Low' THEN 4
        WHEN 'No Data' THEN 5
    END
