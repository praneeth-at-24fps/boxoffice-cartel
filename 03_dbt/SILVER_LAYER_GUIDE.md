# 🎬 BoxOffice CARTEL - dbt Silver Layer Setup

## ✅ Prerequisites Complete
- ✅ Snowflake Bronze layer loaded (45,372 movies)
- ✅ dbt installed and connected to Snowflake

---

## 🚀 Run Silver Layer

### **Step 1: Install dbt Packages**

```bash
cd D:\forge\boxoffice-cartel\03_dbt\boxoffice_cartel
dbt deps
```

This installs `dbt_utils` package needed for tests.

---

### **Step 2: Run Silver Layer Model**

```bash
# Run just the staging model
dbt run --select stg_movies

# Or run all models
dbt run
```

**Expected Output:**
```
Running with dbt=1.x.x
Found 1 model, 0 tests, 0 snapshots, 0 analyses, 0 macros, 0 operations, 0 seed files, 1 source

Concurrency: 4 threads

1 of 1 START sql table model silver.stg_movies ........................ [RUN]
1 of 1 OK created sql table model silver.stg_movies ................... [SUCCESS in 15.2s]

Finished running 1 table model in 0 hours 0 minutes and 15.2 seconds.

Completed successfully
```

---

### **Step 3: Verify Silver Layer in Snowflake**

```sql
-- Check if Silver schema was created
SHOW SCHEMAS IN DATABASE BOXOFFICE_CARTEL;

-- Check row count
SELECT COUNT(*) FROM SILVER.STG_MOVIES;
-- Expected: ~45,000 (some rows filtered for quality)

-- Check sample data
SELECT * FROM SILVER.STG_MOVIES LIMIT 10;

-- Check data types (should be proper types now!)
DESC TABLE SILVER.STG_MOVIES;
```

---

### **Step 4: Run Data Quality Tests**

```bash
# Run tests on Silver layer
dbt test --select stg_movies
```

**Tests include:**
- ✅ movie_id is unique and not null
- ✅ movie_name is not null
- ✅ release_year is not null
- ✅ imdb_rating is between 0-10
- ✅ vote_count is positive
- ✅ language is valid
- ✅ All categories have accepted values

---

## 📊 What Silver Layer Contains

### **Cleaned Data:**
```sql
SELECT 
    movie_id,           -- VARCHAR → VARCHAR (cleaned)
    movie_name,         -- VARCHAR → VARCHAR (trimmed)
    release_year,       -- VARCHAR → INTEGER ✨
    duration_minutes,   -- VARCHAR → INTEGER ✨
    imdb_rating,        -- VARCHAR → FLOAT ✨
    vote_count,         -- VARCHAR → INTEGER ✨
    genre,
    primary_genre,
    language
FROM SILVER.STG_MOVIES
LIMIT 5;
```

### **Derived Fields:**
```sql
SELECT 
    movie_name,
    release_year,
    decade,              -- 1990, 2000, 2010, etc.
    era,                 -- Silent Era, Golden Age, etc.
    duration_category,   -- Short, Medium, Long, Epic
    rating_category,     -- Poor, Average, Good, Excellent
    popularity_tier,     -- Low, Medium, High, Very High
    language_category    -- North/South/East/West Indian
FROM SILVER.STG_MOVIES
LIMIT 5;
```

### **Data Quality Flags:**
```sql
SELECT 
    COUNT(*) AS total_movies,
    SUM(CASE WHEN is_complete THEN 1 ELSE 0 END) AS complete_records,
    SUM(CASE WHEN has_rating THEN 1 ELSE 0 END) AS movies_with_rating,
    SUM(CASE WHEN has_votes THEN 1 ELSE 0 END) AS movies_with_votes
FROM SILVER.STG_MOVIES;
```

---

## 🔍 Verify Data Cleaning

### **Check Year Cleaning:**
```sql
-- Bronze (raw)
SELECT YEAR FROM BRONZE.INDIAN_MOVIES_RAW 
WHERE YEAR LIKE '%Video%' 
LIMIT 5;
-- Result: "2018 Video", "2017 Video"

-- Silver (cleaned)
SELECT release_year FROM SILVER.STG_MOVIES 
WHERE movie_id IN (
    SELECT ID FROM BRONZE.INDIAN_MOVIES_RAW 
    WHERE YEAR LIKE '%Video%' 
    LIMIT 5
);
-- Result: 2018, 2017 (INTEGER!)
```

### **Check Rating Cleaning:**
```sql
-- Bronze (raw)
SELECT RATING FROM BRONZE.INDIAN_MOVIES_RAW 
WHERE RATING = '-' 
LIMIT 5;
-- Result: "-"

-- Silver (cleaned)
SELECT imdb_rating FROM SILVER.STG_MOVIES 
WHERE movie_id IN (
    SELECT ID FROM BRONZE.INDIAN_MOVIES_RAW 
    WHERE RATING = '-' 
    LIMIT 5
);
-- Result: NULL (proper handling!)
```

---

## 📈 Silver Layer Statistics

Run this to see the transformation results:

```sql
SELECT 
    'Total Movies' AS metric,
    COUNT(*)::VARCHAR AS value
FROM SILVER.STG_MOVIES

UNION ALL

SELECT 
    'Languages',
    COUNT(DISTINCT language)::VARCHAR
FROM SILVER.STG_MOVIES

UNION ALL

SELECT 
    'Year Range',
    MIN(release_year)::VARCHAR || ' - ' || MAX(release_year)::VARCHAR
FROM SILVER.STG_MOVIES

UNION ALL

SELECT 
    'Avg Rating',
    ROUND(AVG(imdb_rating), 2)::VARCHAR
FROM SILVER.STG_MOVIES
WHERE imdb_rating IS NOT NULL

UNION ALL

SELECT 
    'Movies with Ratings',
    SUM(CASE WHEN has_rating THEN 1 ELSE 0 END)::VARCHAR
FROM SILVER.STG_MOVIES;
```

---

## ✅ Success Criteria

Silver layer is complete when:
- ✅ `SILVER.STG_MOVIES` table exists
- ✅ ~45,000 rows loaded
- ✅ All data types are proper (INTEGER, FLOAT, not VARCHAR)
- ✅ "2018 Video" → 2018 (cleaned)
- ✅ "-" → NULL (cleaned)
- ✅ All dbt tests pass

---

## 🎯 Next Steps

Once Silver layer is verified:

1. ✅ **Silver Layer Complete!**
2. 🔄 **Create Gold Layer** (star schema with dimensions and facts)
3. 📊 **Connect Power BI** to Gold layer
4. 🎨 **Build Dashboard**

---

## 🔧 Troubleshooting

### Issue: "Relation does not exist"
```bash
# Make sure you're in the right directory
cd D:\forge\boxoffice-cartel\03_dbt\boxoffice_cartel

# Check dbt can find your models
dbt ls
```

### Issue: "Database error"
```bash
# Test connection
dbt debug

# Check profiles.yml is configured correctly
```

### Issue: "Tests failing"
```bash
# Run models first, then tests
dbt run
dbt test
```

---

**Run `dbt run --select stg_movies` to build the Silver layer!** 🚀
