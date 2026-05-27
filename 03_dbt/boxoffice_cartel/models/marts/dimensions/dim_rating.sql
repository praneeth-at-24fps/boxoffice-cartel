{{
    config(
        materialized='table',
        schema='gold'
    )
}}

SELECT 
    MD5(rating_category) AS rating_key,
    rating_category,
    
    -- Rating ranges
    CASE 
        WHEN rating_category = 'Poor' THEN 0.0
        WHEN rating_category = 'Average' THEN 4.0
        WHEN rating_category = 'Good' THEN 6.0
        WHEN rating_category = 'Excellent' THEN 8.0
        ELSE NULL
    END AS rating_min,
    
    CASE 
        WHEN rating_category = 'Poor' THEN 3.9
        WHEN rating_category = 'Average' THEN 5.9
        WHEN rating_category = 'Good' THEN 7.9
        WHEN rating_category = 'Excellent' THEN 10.0
        ELSE NULL
    END AS rating_max,
    
    -- Quality tier
    CASE 
        WHEN rating_category = 'Poor' THEN 'Low'
        WHEN rating_category = 'Average' THEN 'Medium'
        WHEN rating_category = 'Good' THEN 'High'
        WHEN rating_category = 'Excellent' THEN 'Premium'
        ELSE 'Unknown'
    END AS quality_tier,
    
    CASE 
        WHEN rating_category = 'Excellent' THEN TRUE
        ELSE FALSE
    END AS is_critically_acclaimed,
    
    CURRENT_TIMESTAMP() AS created_at

FROM (
    SELECT 'Poor' AS rating_category
    UNION ALL SELECT 'Average'
    UNION ALL SELECT 'Good'
    UNION ALL SELECT 'Excellent'
    UNION ALL SELECT 'Not Rated'
)
ORDER BY 
    CASE rating_category
        WHEN 'Excellent' THEN 1
        WHEN 'Good' THEN 2
        WHEN 'Average' THEN 3
        WHEN 'Poor' THEN 4
        WHEN 'Not Rated' THEN 5
    END
