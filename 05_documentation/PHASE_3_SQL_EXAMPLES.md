# 🔍 Phase 3: Hands-On SQL Examples

## 📋 Table of Contents
1. [Exploring Silver Layer](#exploring-silver-layer)
2. [Exploring Gold Layer](#exploring-gold-layer)
3. [Star Schema Queries](#star-schema-queries)
4. [Before vs After Comparisons](#before-vs-after-comparisons)
5. [Data Quality Checks](#data-quality-checks)

---

## 🥈 Exploring Silver Layer

### **1. View the Cleaned Data**

```sql
-- See the first 10 cleaned movies
SELECT 
    movie_id,
    movie_name,
    release_year,
    duration_minutes,
    imdb_rating,
    vote_count,
    language,
    primary_genre,
    decade,
    era,
    rating_category,
    popularity_tier
FROM SILVER_silver.STG_MOVIES
LIMIT 10;
```

**What you'll see:**
- Proper data types (INTEGER, FLOAT)
- Clean values (no "-" or commas)
- Derived fields (decade, era, categories)

---

### **2. Check Data Quality Flags**

```sql
-- How many movies have complete data?
SELECT 
    is_complete,
    COUNT(*) AS movie_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS percentage
FROM SILVER_silver.STG_MOVIES
GROUP BY is_complete;
```

**Expected Output:**
```
is_complete | movie_count | percentage
------------|-------------|------------
TRUE        | 45,000      | 99.2%
FALSE       | 372         | 0.8%
```

---

### **3. Explore Derived Fields**

```sql
-- Distribution of movies by era
SELECT 
    era,
    COUNT(*) AS total_movies,
    MIN(release_year) AS first_year,
    MAX(release_year) AS last_year,
    ROUND(AVG(imdb_rating), 2) AS avg_rating
FROM SILVER_silver.STG_MOVIES
GROUP BY era
ORDER BY first_year;
```

**Expected Output:**
```
era            | total_movies | first_year | last_year | avg_rating
---------------|--------------|------------|-----------|------------
Silent Era     | 245          | 1913       | 1939      | 6.8
Golden Age     | 3,892        | 1940       | 1969      | 6.5
Modern Era     | 12,456       | 1970       | 1999      | 6.3
Contemporary   | 28,407       | 2000       | 2024      | 6.1
```

---

### **4. Rating Categories Breakdown**

```sql
-- How are movies distributed by rating?
SELECT 
    rating_category,
    COUNT(*) AS movie_count,
    MIN(imdb_rating) AS min_rating,
    MAX(imdb_rating) AS max_rating,
    ROUND(AVG(vote_count), 0) AS avg_votes
FROM SILVER_silver.STG_MOVIES
WHERE has_rating = TRUE
GROUP BY rating_category
ORDER BY min_rating DESC;
```

---

### **5. Language Categories**

```sql
-- Regional distribution
SELECT 
    language_category,
    COUNT(*) AS total_movies,
    COUNT(DISTINCT language) AS unique_languages,
    ROUND(AVG(imdb_rating), 2) AS avg_rating
FROM SILVER_silver.STG_MOVIES
GROUP BY language_category
ORDER BY total_movies DESC;
```

**Expected Output:**
```
language_category | total_movies | unique_languages | avg_rating
------------------|--------------|------------------|------------
North Indian      | 18,234       | 4                | 6.2
South Indian      | 21,023       | 4                | 6.4
West Indian       | 3,892        | 3                | 6.3
East Indian       | 1,823        | 3                | 6.5
Other             | 28           | 5                | 6.1
```

---

## 🥇 Exploring Gold Layer

### **6. View Dimension Tables**

```sql
-- DIM_LANGUAGE: All languages with statistics
SELECT 
    language_name,
    regional_industry,
    total_movies,
    avg_rating,
    is_major_language
FROM SILVER_gold.DIM_LANGUAGE
ORDER BY total_movies DESC
LIMIT 10;
```

**Expected Output:**
```
language_name | regional_industry | total_movies | avg_rating | is_major_language
--------------|-------------------|--------------|------------|-------------------
Hindi         | Bollywood         | 13,529       | 6.2        | TRUE
Tamil         | Kollywood         | 5,527        | 6.5        | TRUE
Malayalam     | Mollywood         | 5,506        | 6.4        | TRUE
Telugu        | Tollywood         | 4,987        | 6.3        | FALSE
Kannada       | Sandalwood        | 3,245        | 6.2        | FALSE
```

---

```sql
-- DIM_TIME: Years with era classification
SELECT 
    year,
    decade,
    era,
    is_current_decade
FROM SILVER_gold.DIM_TIME
WHERE year >= 2020
ORDER BY year DESC;
```

**Expected Output:**
```
year | decade | era           | is_current_decade
-----|--------|---------------|-------------------
2024 | 2020   | Contemporary  | TRUE
2023 | 2020   | Contemporary  | TRUE
2022 | 2020   | Contemporary  | TRUE
2021 | 2020   | Contemporary  | TRUE
2020 | 2020   | Contemporary  | TRUE
```

---

```sql
-- DIM_RATING: Rating categories
SELECT 
    rating_category,
    min_rating,
    max_rating,
    total_movies
FROM SILVER_gold.DIM_RATING
ORDER BY min_rating DESC;
```

**Expected Output:**
```
rating_category | min_rating | max_rating | total_movies
----------------|------------|------------|-------------
Excellent       | 8.0        | 10.0       | 1,234
Good            | 6.0        | 7.9        | 15,678
Average         | 4.0        | 5.9        | 8,456
Poor            | 0.0        | 3.9        | 892
Not Rated       | NULL       | NULL       | 18,740
```

---

### **7. Fact Table Overview**

```sql
-- FCT_MOVIES: Sample records with all keys
SELECT 
    movie_id,
    movie_name,
    language_key,
    genre_key,
    time_key,
    rating_key,
    popularity_key,
    imdb_rating,
    vote_count,
    duration_minutes
FROM SILVER_gold.FCT_MOVIES
LIMIT 5;
```

---

## ⭐ Star Schema Queries

### **8. Join Fact with All Dimensions**

```sql
-- Complete movie information from star schema
SELECT 
    f.movie_name,
    l.language_name,
    l.regional_industry,
    g.primary_genre,
    t.year,
    t.decade,
    t.era,
    r.rating_category,
    p.popularity_tier,
    f.imdb_rating,
    f.vote_count
FROM SILVER_gold.FCT_MOVIES f
JOIN SILVER_gold.DIM_LANGUAGE l ON f.language_key = l.language_key
JOIN SILVER_gold.DIM_GENRE g ON f.genre_key = g.genre_key
JOIN SILVER_gold.DIM_TIME t ON f.time_key = t.time_key
JOIN SILVER_gold.DIM_RATING r ON f.rating_key = r.rating_key
JOIN SILVER_gold.DIM_POPULARITY p ON f.popularity_key = p.popularity_key
LIMIT 10;
```

**This is the power of star schema!** One query gives you everything.

---

### **9. Top Movies by Industry**

```sql
-- Top 5 movies from each regional industry
SELECT 
    l.regional_industry,
    f.movie_name,
    f.imdb_rating,
    f.vote_count,
    t.year
FROM SILVER_gold.FCT_MOVIES f
JOIN SILVER_gold.DIM_LANGUAGE l ON f.language_key = l.language_key
JOIN SILVER_gold.DIM_TIME t ON f.time_key = t.time_key
WHERE f.has_rating = TRUE
  AND f.vote_count >= 1000
QUALIFY ROW_NUMBER() OVER (
    PARTITION BY l.regional_industry 
    ORDER BY f.imdb_rating DESC, f.vote_count DESC
) <= 5
ORDER BY l.regional_industry, f.imdb_rating DESC;
```

---

### **10. Decade-wise Performance**

```sql
-- How has each industry performed over decades?
SELECT 
    l.regional_industry,
    t.decade,
    COUNT(*) AS total_movies,
    ROUND(AVG(f.imdb_rating), 2) AS avg_rating,
    SUM(f.vote_count) AS total_votes
FROM SILVER_gold.FCT_MOVIES f
JOIN SILVER_gold.DIM_LANGUAGE l ON f.language_key = l.language_key
JOIN SILVER_gold.DIM_TIME t ON f.time_key = t.time_key
WHERE f.has_rating = TRUE
GROUP BY l.regional_industry, t.decade
ORDER BY l.regional_industry, t.decade;
```

---

### **11. Genre Preferences by Region**

```sql
-- What genres are popular in each regional industry?
SELECT 
    l.regional_industry,
    g.primary_genre,
    COUNT(*) AS movie_count,
    ROUND(AVG(f.imdb_rating), 2) AS avg_rating,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY l.regional_industry), 2) AS percentage
FROM SILVER_gold.FCT_MOVIES f
JOIN SILVER_gold.DIM_LANGUAGE l ON f.language_key = l.language_key
JOIN SILVER_gold.DIM_GENRE g ON f.genre_key = g.genre_key
WHERE l.is_major_language = TRUE
GROUP BY l.regional_industry, g.primary_genre
QUALIFY ROW_NUMBER() OVER (
    PARTITION BY l.regional_industry 
    ORDER BY COUNT(*) DESC
) <= 5
ORDER BY l.regional_industry, movie_count DESC;
```

---

### **12. Era Comparison**

```sql
-- Compare different eras across industries
SELECT 
    t.era,
    l.regional_industry,
    COUNT(*) AS total_movies,
    ROUND(AVG(f.imdb_rating), 2) AS avg_rating,
    MAX(f.imdb_rating) AS best_rating
FROM SILVER_gold.FCT_MOVIES f
JOIN SILVER_gold.DIM_LANGUAGE l ON f.language_key = l.language_key
JOIN SILVER_gold.DIM_TIME t ON f.time_key = t.time_key
WHERE l.is_major_language = TRUE
  AND f.has_rating = TRUE
GROUP BY t.era, l.regional_industry
ORDER BY t.era, total_movies DESC;
```

---

## 🔄 Before vs After Comparisons

### **13. Bronze vs Silver: Data Type Comparison**

```sql
-- BRONZE (Raw data)
SELECT 
    YEAR,              -- VARCHAR: "2018 Video"
    TIMING_MIN,        -- VARCHAR: "134 min"
    RATING,            -- VARCHAR: "7.5" or "-"
    VOTES              -- VARCHAR: "1,892"
FROM BRONZE.INDIAN_MOVIES_RAW
LIMIT 5;

-- SILVER (Cleaned data)
SELECT 
    release_year,      -- INTEGER: 2018
    duration_minutes,  -- INTEGER: 134
    imdb_rating,       -- FLOAT: 7.5 or NULL
    vote_count         -- INTEGER: 1892
FROM SILVER_silver.STG_MOVIES
LIMIT 5;
```

---

### **14. Silver vs Gold: Aggregation Comparison**

```sql
-- SILVER: Calculate on the fly (SLOW)
SELECT 
    language,
    COUNT(*) AS total_movies,
    AVG(imdb_rating) AS avg_rating
FROM SILVER_silver.STG_MOVIES
GROUP BY language
ORDER BY total_movies DESC;
-- Scans ~45,000 rows

-- GOLD: Pre-calculated (FAST)
SELECT 
    language_name,
    total_movies,
    avg_rating
FROM SILVER_gold.DIM_LANGUAGE
ORDER BY total_movies DESC;
-- Scans only 19 rows!
```

---

## ✅ Data Quality Checks

### **15. Deduplication Verification**

```sql
-- Check for duplicates in Silver
SELECT 
    movie_id,
    COUNT(*) AS duplicate_count
FROM SILVER_silver.STG_MOVIES
GROUP BY movie_id
HAVING COUNT(*) > 1;
-- Should return 0 rows if no duplicates

-- Check for duplicates in Gold (should be none)
SELECT 
    movie_id,
    COUNT(*) AS duplicate_count
FROM SILVER_gold.FCT_MOVIES
GROUP BY movie_id
HAVING COUNT(*) > 1;
-- Should return 0 rows
```

---

### **16. Referential Integrity Check**

```sql
-- Verify all fact records have matching dimensions
SELECT 
    'Language' AS dimension,
    COUNT(*) AS orphaned_records
FROM SILVER_gold.FCT_MOVIES f
LEFT JOIN SILVER_gold.DIM_LANGUAGE l ON f.language_key = l.language_key
WHERE l.language_key IS NULL

UNION ALL

SELECT 
    'Genre',
    COUNT(*)
FROM SILVER_gold.FCT_MOVIES f
LEFT JOIN SILVER_gold.DIM_GENRE g ON f.genre_key = g.genre_key
WHERE g.genre_key IS NULL

UNION ALL

SELECT 
    'Time',
    COUNT(*)
FROM SILVER_gold.FCT_MOVIES f
LEFT JOIN SILVER_gold.DIM_TIME t ON f.time_key = t.time_key
WHERE t.time_key IS NULL;

-- All counts should be 0
```

---

### **17. Data Completeness Check**

```sql
-- Check data completeness across layers
SELECT 
    'Bronze' AS layer,
    COUNT(*) AS total_records,
    COUNT(DISTINCT ID) AS unique_movies
FROM BRONZE.INDIAN_MOVIES_RAW

UNION ALL

SELECT 
    'Silver',
    COUNT(*),
    COUNT(DISTINCT movie_id)
FROM SILVER_silver.STG_MOVIES

UNION ALL

SELECT 
    'Gold',
    COUNT(*),
    COUNT(DISTINCT movie_id)
FROM SILVER_gold.FCT_MOVIES;
```

**Expected Output:**
```
layer  | total_records | unique_movies
-------|---------------|---------------
Bronze | 45,372        | 45,372
Silver | 45,000        | 45,000
Gold   | 43,000        | 43,000
```

---

### **18. Rating Distribution Check**

```sql
-- Verify rating categories are correctly assigned
SELECT 
    rating_category,
    MIN(imdb_rating) AS actual_min,
    MAX(imdb_rating) AS actual_max,
    COUNT(*) AS movie_count
FROM SILVER_silver.STG_MOVIES
WHERE has_rating = TRUE
GROUP BY rating_category
ORDER BY actual_min DESC;
```

**Expected Output:**
```
rating_category | actual_min | actual_max | movie_count
----------------|------------|------------|-------------
Excellent       | 8.0        | 9.8        | 1,234
Good            | 6.0        | 7.9        | 15,678
Average         | 4.0        | 5.9        | 8,456
Poor            | 1.2        | 3.9        | 892
```

---

## 🎯 Business Analytics Queries

### **19. Industry Growth Analysis**

```sql
-- Which industries are growing fastest?
WITH yearly_counts AS (
    SELECT 
        l.regional_industry,
        t.year,
        COUNT(*) AS movies_that_year
    FROM SILVER_gold.FCT_MOVIES f
    JOIN SILVER_gold.DIM_LANGUAGE l ON f.language_key = l.language_key
    JOIN SILVER_gold.DIM_TIME t ON f.time_key = t.time_key
    WHERE t.year >= 2010
    GROUP BY l.regional_industry, t.year
)
SELECT 
    regional_industry,
    year,
    movies_that_year,
    LAG(movies_that_year) OVER (PARTITION BY regional_industry ORDER BY year) AS previous_year,
    movies_that_year - LAG(movies_that_year) OVER (PARTITION BY regional_industry ORDER BY year) AS growth,
    ROUND(
        (movies_that_year - LAG(movies_that_year) OVER (PARTITION BY regional_industry ORDER BY year)) * 100.0 
        / LAG(movies_that_year) OVER (PARTITION BY regional_industry ORDER BY year), 
        2
    ) AS growth_percentage
FROM yearly_counts
ORDER BY regional_industry, year;
```

---

### **20. Quality vs Popularity Analysis**

```sql
-- Are highly-rated movies also popular?
SELECT 
    r.rating_category,
    p.popularity_tier,
    COUNT(*) AS movie_count,
    ROUND(AVG(f.imdb_rating), 2) AS avg_rating,
    ROUND(AVG(f.vote_count), 0) AS avg_votes
FROM SILVER_gold.FCT_MOVIES f
JOIN SILVER_gold.DIM_RATING r ON f.rating_key = r.rating_key
JOIN SILVER_gold.DIM_POPULARITY p ON f.popularity_key = p.popularity_key
WHERE f.has_rating = TRUE
  AND f.has_votes = TRUE
GROUP BY r.rating_category, p.popularity_tier
ORDER BY r.rating_category, p.popularity_tier;
```

---

## 🚀 Performance Comparison

### **21. Query Performance Test**

```sql
-- Test 1: Aggregate from Silver (slower)
-- Run this and note the execution time
SELECT 
    language,
    COUNT(*) AS total_movies,
    AVG(imdb_rating) AS avg_rating,
    SUM(vote_count) AS total_votes
FROM SILVER_silver.STG_MOVIES
GROUP BY language;

-- Test 2: Read from Gold dimension (faster)
-- Run this and note the execution time
SELECT 
    language_name,
    total_movies,
    avg_rating,
    total_votes
FROM SILVER_gold.DIM_LANGUAGE;

-- Gold should be significantly faster!
```

---

## 📊 Summary Statistics

### **22. Complete Data Pipeline Summary**

```sql
SELECT 
    'Total Movies (Bronze)' AS metric,
    COUNT(*)::VARCHAR AS value
FROM BRONZE.INDIAN_MOVIES_RAW

UNION ALL

SELECT 
    'Total Movies (Silver)',
    COUNT(*)::VARCHAR
FROM SILVER_silver.STG_MOVIES

UNION ALL

SELECT 
    'Total Movies (Gold)',
    COUNT(*)::VARCHAR
FROM SILVER_gold.FCT_MOVIES

UNION ALL

SELECT 
    'Languages',
    COUNT(*)::VARCHAR
FROM SILVER_gold.DIM_LANGUAGE

UNION ALL

SELECT 
    'Genres',
    COUNT(*)::VARCHAR
FROM SILVER_gold.DIM_GENRE

UNION ALL

SELECT 
    'Years',
    COUNT(*)::VARCHAR
FROM SILVER_gold.DIM_TIME

UNION ALL

SELECT 
    'Average Rating',
    ROUND(AVG(imdb_rating), 2)::VARCHAR
FROM SILVER_gold.FCT_MOVIES
WHERE has_rating = TRUE;
```

---

## 🎓 Practice Exercises

Try writing these queries yourself:

1. **Find the longest movie in each language**
2. **Calculate the average duration by decade**
3. **Find movies that are both "Excellent" and "Very High" popularity**
4. **Compare North Indian vs South Indian cinema ratings**
5. **Find the most productive year for each industry**

---

**Now you can explore your data!** 🔍

Run these queries in Snowflake to understand your transformations better.
