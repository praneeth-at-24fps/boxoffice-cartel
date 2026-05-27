# 🧹 Data Quality Issues & Cleaning Strategy

## ❌ **Issues Found in Source Data**

### **1. YEAR Column Issues**
**Problem:** Contains text instead of numbers
```
Examples:
- "2018 Video" → Should be: 2018
- "2017 Video" → Should be: 2017
- "2020 TV Movie" → Should be: 2020
- "2019" → OK (already numeric)
```

**Cleaning Strategy (dbt Silver):**
```sql
-- Extract numeric year from text
CAST(REGEXP_SUBSTR(YEAR, '[0-9]{4}') AS INTEGER) AS release_year
```

---

### **2. RATING Column Issues**
**Problem:** Contains "-" for missing values
```
Examples:
- "7.5" → OK
- "-" → Should be: NULL
- "" → Should be: NULL
```

**Cleaning Strategy (dbt Silver):**
```sql
-- Convert to FLOAT, handle missing values
CASE 
    WHEN RATING = '-' OR RATING IS NULL THEN NULL
    ELSE TRY_CAST(RATING AS FLOAT)
END AS imdb_rating
```

---

### **3. VOTES Column Issues**
**Problem:** Contains "-" and may have commas
```
Examples:
- "1,234" → Should be: 1234
- "-" → Should be: NULL
- "10000" → OK
```

**Cleaning Strategy (dbt Silver):**
```sql
-- Remove commas and convert to INTEGER
CASE 
    WHEN VOTES = '-' OR VOTES IS NULL THEN NULL
    ELSE TRY_CAST(REPLACE(VOTES, ',', '') AS INTEGER)
END AS vote_count
```

---

### **4. TIMING_MIN Column Issues**
**Problem:** May contain text like "5 min"
```
Examples:
- "120" → OK
- "5 min" → Should be: 5
- "90 min" → Should be: 90
```

**Cleaning Strategy (dbt Silver):**
```sql
-- Extract numeric duration
TRY_CAST(REGEXP_SUBSTR(TIMING_MIN, '[0-9]+') AS INTEGER) AS duration_minutes
```

---

## ✅ **Bronze Layer Strategy**

### **Why VARCHAR for Everything?**

1. **Accept ALL data** - No load failures
2. **Preserve original** - Keep exact source values
3. **Clean later** - Transformation in dbt (version controlled)
4. **Audit trail** - Can always see original values

### **Bronze Table Schema:**
```sql
CREATE TABLE BRONZE.INDIAN_MOVIES_RAW (
    ID VARCHAR(50),
    MOVIE_NAME VARCHAR(500),
    YEAR VARCHAR(50),          -- "2018 Video", "2020", etc.
    TIMING_MIN VARCHAR(50),    -- "120", "5 min", etc.
    RATING VARCHAR(50),        -- "7.5", "-", NULL
    VOTES VARCHAR(50),         -- "1,234", "-", NULL
    GENRE VARCHAR(200),
    LANGUAGE VARCHAR(50),
    _LOADED_AT TIMESTAMP_NTZ,
    _SOURCE_FILE VARCHAR(200)
);
```

---

## 🔄 **Silver Layer Cleaning (dbt)**

### **Example dbt Model: `stg_movies.sql`**

```sql
WITH source AS (
    SELECT * FROM {{ source('bronze', 'indian_movies_raw') }}
),

cleaned AS (
    SELECT 
        -- IDs
        ID AS movie_id,
        TRIM(MOVIE_NAME) AS movie_name,
        
        -- Clean YEAR: Extract numeric year from text
        TRY_CAST(
            REGEXP_SUBSTR(YEAR, '[0-9]{4}')
        AS INTEGER) AS release_year,
        
        -- Clean DURATION: Extract numeric minutes
        TRY_CAST(
            REGEXP_SUBSTR(TIMING_MIN, '[0-9]+')
        AS INTEGER) AS duration_minutes,
        
        -- Clean RATING: Convert to FLOAT, handle "-"
        CASE 
            WHEN RATING = '-' OR RATING IS NULL THEN NULL
            ELSE TRY_CAST(RATING AS FLOAT)
        END AS imdb_rating,
        
        -- Clean VOTES: Remove commas, convert to INTEGER
        CASE 
            WHEN VOTES = '-' OR VOTES IS NULL THEN NULL
            ELSE TRY_CAST(REPLACE(VOTES, ',', '') AS INTEGER)
        END AS vote_count,
        
        -- Clean text fields
        TRIM(GENRE) AS genre,
        LOWER(TRIM(LANGUAGE)) AS language,
        
        -- Metadata
        _LOADED_AT,
        _SOURCE_FILE
        
    FROM source
    WHERE ID IS NOT NULL  -- Remove rows without ID
)

SELECT * FROM cleaned
WHERE release_year BETWEEN 1900 AND 2030  -- Data quality filter
```

---

## 📊 **Expected Data Quality After Cleaning**

| Metric | Bronze (Raw) | Silver (Cleaned) |
|--------|--------------|------------------|
| **Total Rows** | ~45,372 | ~45,000 (after filtering) |
| **YEAR Issues** | ~100-200 with "Video" | 0 (all numeric) |
| **Missing Ratings** | ~5,000 ("-" values) | ~5,000 (NULL) |
| **Missing Votes** | ~10,000 ("-" values) | ~10,000 (NULL) |
| **Data Types** | All VARCHAR | Proper types (INT, FLOAT) |

---

## 🎯 **Benefits of This Approach**

1. **No Load Failures** ✅
   - All data loads successfully
   - No conversion errors during load

2. **Preserve Original** ✅
   - Can always audit source data
   - Traceability for data issues

3. **Clean Transformations** ✅
   - Version controlled in dbt
   - Repeatable and testable
   - Easy to modify cleaning logic

4. **Data Quality Tests** ✅
   - dbt tests for data quality
   - Catch issues early
   - Monitor data drift

---

## 🚀 **Next Steps**

1. ✅ **Load Bronze** - All data as VARCHAR (no errors!)
2. 🔄 **Create dbt Silver** - Clean and convert data types
3. 📊 **Create dbt Gold** - Business logic and analytics
4. 🎨 **Build Power BI** - Visualize clean data

---

**This is the industry-standard ELT pattern!** 🏆
