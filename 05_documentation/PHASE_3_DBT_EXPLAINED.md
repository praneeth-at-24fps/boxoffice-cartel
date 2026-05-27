# 🔧 Phase 3: dbt Transformations - Complete Explanation

## 📋 Table of Contents
1. [What is dbt?](#what-is-dbt)
2. [Project Structure](#project-structure)
3. [The Transformation Journey](#the-transformation-journey)
4. [Silver Layer Deep Dive](#silver-layer-deep-dive)
5. [Gold Layer Deep Dive](#gold-layer-deep-dive)
6. [Data Quality & Testing](#data-quality--testing)
7. [Key Concepts Explained](#key-concepts-explained)

---

## 🎯 What is dbt?

**dbt (Data Build Tool)** is a transformation tool that allows you to write SQL SELECT statements and turn them into tables and views in your data warehouse.

### **Why We Use dbt:**
- ✅ **Version Control** - All transformations in SQL files
- ✅ **Testing** - Built-in data quality tests
- ✅ **Documentation** - Auto-generated docs
- ✅ **Modularity** - Reusable SQL models
- ✅ **Dependency Management** - Automatic execution order

### **The dbt Philosophy:**
```
Raw Data (Bronze) 
    → Clean Data (Silver) 
    → Business Metrics (Gold)
```

This is called the **Medallion Architecture**.

---

## 📁 Project Structure

```
03_dbt/boxoffice_cartel/
├── dbt_project.yml          # Project configuration
├── packages.yml             # External packages (dbt_utils)
├── models/
│   ├── sources.yml          # Define Bronze layer source
│   ├── staging/             # SILVER LAYER
│   │   ├── stg_movies.sql   # Main transformation
│   │   └── schema.yml       # Tests & documentation
│   └── marts/               # GOLD LAYER
│       ├── dimensions/      # 5 dimension tables
│       │   ├── dim_language.sql
│       │   ├── dim_genre.sql
│       │   ├── dim_time.sql
│       │   ├── dim_rating.sql
│       │   └── dim_popularity.sql
│       ├── facts/           # 1 fact table
│       │   └── fct_movies.sql
│       └── schema.yml       # Tests & documentation
└── profiles.yml             # Snowflake connection (in ~/.dbt/)
```

---

## 🔄 The Transformation Journey

### **Step 1: Define the Source (Bronze Layer)**

**File:** `models/sources.yml`

```yaml
sources:
  - name: bronze
    database: boxoffice_cartel
    schema: bronze
    tables:
      - name: indian_movies_raw
        description: "Raw data - 45,372 movies"
```

**What this does:**
- Tells dbt where to find the raw data
- Creates a reference: `{{ source('bronze', 'indian_movies_raw') }}`
- Documents the source table

---

### **Step 2: Transform to Silver Layer**

**File:** `models/staging/stg_movies.sql`

This is the **most important transformation** - it cleans and enriches the raw data.

#### **What Happens Here:**

**1. Data Type Conversion**
```sql
-- Raw: year = "2018 Video" (VARCHAR)
-- Clean: release_year = 2018 (INTEGER)

TRY_CAST(
    REGEXP_SUBSTR(YEAR, '[0-9]{4}')
AS INTEGER) AS release_year
```

**2. Handling Missing Values**
```sql
-- Raw: rating = "-" or NULL
-- Clean: imdb_rating = NULL (proper NULL)

CASE 
    WHEN RATING = '-' OR RATING IS NULL THEN NULL
    ELSE TRY_CAST(RATING AS FLOAT)
END AS imdb_rating
```

**3. Data Cleaning**
```sql
-- Raw: votes = "1,892" (VARCHAR with comma)
-- Clean: vote_count = 1892 (INTEGER)

TRY_CAST(
    REPLACE(VOTES, ',', '') 
AS INTEGER) AS vote_count
```

**4. Derived Fields - Decade**
```sql
-- If release_year = 2018
-- Then decade = 2010

FLOOR(release_year / 10) * 10 AS decade
```

**5. Derived Fields - Era Classification**
```sql
CASE 
    WHEN release_year < 1940 THEN 'Silent Era'
    WHEN release_year BETWEEN 1940 AND 1969 THEN 'Golden Age'
    WHEN release_year BETWEEN 1970 AND 1999 THEN 'Modern Era'
    WHEN release_year >= 2000 THEN 'Contemporary'
END AS era
```

**6. Derived Fields - Rating Categories**
```sql
CASE 
    WHEN imdb_rating >= 8.0 THEN 'Excellent'
    WHEN imdb_rating >= 6.0 THEN 'Good'
    WHEN imdb_rating >= 4.0 THEN 'Average'
    WHEN imdb_rating < 4.0 THEN 'Poor'
    ELSE 'Not Rated'
END AS rating_category
```

**7. Derived Fields - Language Categories**
```sql
CASE 
    WHEN language IN ('hindi', 'urdu', 'punjabi') THEN 'North Indian'
    WHEN language IN ('tamil', 'telugu', 'malayalam') THEN 'South Indian'
    WHEN language IN ('bengali', 'assamese', 'odia') THEN 'East Indian'
    WHEN language IN ('marathi', 'gujarati') THEN 'West Indian'
    ELSE 'Other'
END AS language_category
```

**8. Data Quality Flags**
```sql
-- Flag 1: Is the record complete?
CASE 
    WHEN ID IS NOT NULL 
        AND MOVIE_NAME IS NOT NULL 
        AND LANGUAGE IS NOT NULL 
    THEN TRUE 
    ELSE FALSE 
END AS is_complete

-- Flag 2: Does it have a rating?
CASE 
    WHEN RATING IS NOT NULL AND RATING != '-' 
    THEN TRUE 
    ELSE FALSE 
END AS has_rating
```

#### **Result:**
- **Input:** 45,372 raw records (all VARCHAR)
- **Output:** ~45,000 clean records (proper data types)
- **Added:** 10+ derived fields
- **Quality:** Data quality flags for filtering

---

### **Step 3: Build Gold Layer (Star Schema)**

The Gold layer creates a **Star Schema** - the industry standard for analytics.

#### **What is a Star Schema?**

```
        DIM_TIME
           |
           |
DIM_LANG - FCT_MOVIES - DIM_RATING
           |
           |
      DIM_GENRE
           |
      DIM_POPULARITY
```

**Components:**
- **1 Fact Table** (center) - Contains measurements/metrics
- **5 Dimension Tables** (points) - Contains descriptive attributes

---

## ⭐ Gold Layer Deep Dive

### **Dimension 1: DIM_LANGUAGE**

**File:** `models/marts/dimensions/dim_language.sql`

**Purpose:** Store language information and statistics

**What it does:**

```sql
-- 1. Group movies by language
SELECT 
    language,
    COUNT(*) AS total_movies,
    AVG(imdb_rating) AS avg_rating,
    SUM(vote_count) AS total_votes
FROM stg_movies
GROUP BY language

-- 2. Create surrogate key
MD5(language) AS language_key

-- 3. Map to regional industries
CASE 
    WHEN language = 'hindi' THEN 'Bollywood'
    WHEN language = 'tamil' THEN 'Kollywood'
    WHEN language = 'telugu' THEN 'Tollywood'
    WHEN language = 'malayalam' THEN 'Mollywood'
    ...
END AS regional_industry
```

**Output Table:**
| language_key | language_code | language_name | regional_industry | total_movies | avg_rating |
|--------------|---------------|---------------|-------------------|--------------|------------|
| abc123... | hindi | Hindi | Bollywood | 13,529 | 6.2 |
| def456... | tamil | Tamil | Kollywood | 5,527 | 6.5 |

**Why this matters:**
- Pre-calculated statistics (fast queries)
- Industry name mapping
- Easy to join with fact table

---

### **Dimension 2: DIM_TIME**

**File:** `models/marts/dimensions/dim_time.sql`

**Purpose:** Store time-related attributes

**What it does:**

```sql
-- 1. Get all unique years from movies
SELECT DISTINCT release_year FROM stg_movies

-- 2. Calculate decade and era for each year
SELECT 
    year,
    FLOOR(year / 10) * 10 AS decade,
    CASE 
        WHEN year < 1940 THEN 'Silent Era'
        WHEN year BETWEEN 1940 AND 1969 THEN 'Golden Age'
        ...
    END AS era
```

**Output Table:**
| time_key | year | decade | era | is_current_decade |
|----------|------|--------|-----|-------------------|
| xyz789... | 2018 | 2010 | Contemporary | FALSE |
| abc123... | 2024 | 2020 | Contemporary | TRUE |

**Why this matters:**
- Easy time-based filtering
- Pre-calculated decade/era
- Supports time intelligence in Power BI

---

### **Dimension 3: DIM_GENRE**

**Purpose:** Store genre information

**What it does:**
- Extracts all unique genres
- Calculates genre statistics
- Creates genre categories

---

### **Dimension 4: DIM_RATING**

**Purpose:** Store rating categories

**Output:**
| rating_key | rating_category | min_rating | max_rating |
|------------|-----------------|------------|------------|
| abc... | Excellent | 8.0 | 10.0 |
| def... | Good | 6.0 | 7.9 |
| ghi... | Average | 4.0 | 5.9 |

---

### **Dimension 5: DIM_POPULARITY**

**Purpose:** Store popularity tiers based on vote count

**Output:**
| popularity_key | popularity_tier | min_votes | max_votes |
|----------------|-----------------|-----------|-----------|
| abc... | Very High | 10,000 | 999,999,999 |
| def... | High | 1,000 | 9,999 |

---

### **Fact Table: FCT_MOVIES**

**File:** `models/marts/facts/fct_movies.sql`

**Purpose:** Central table connecting all dimensions with metrics

**What it does:**

**1. Deduplication**
```sql
-- Keep only the best record per movie
ROW_NUMBER() OVER (
    PARTITION BY movie_id 
    ORDER BY 
        is_complete DESC,  -- Prefer complete records
        has_rating DESC,   -- Prefer records with ratings
        transformed_at DESC -- Prefer most recent
) AS row_num

WHERE row_num = 1
```

**2. Join to All Dimensions**
```sql
SELECT 
    m.movie_id,
    m.movie_name,
    
    -- Foreign keys to dimensions
    l.language_key,
    g.genre_key,
    t.time_key,
    r.rating_key,
    p.popularity_key,
    
    -- Metrics (facts)
    m.imdb_rating,
    m.vote_count,
    m.duration_minutes
    
FROM stg_movies m
LEFT JOIN dim_language l ON m.language = l.language_code
LEFT JOIN dim_genre g ON m.primary_genre = g.primary_genre
LEFT JOIN dim_time t ON m.release_year = t.year
LEFT JOIN dim_rating r ON m.rating_category = r.rating_category
LEFT JOIN dim_popularity p ON m.popularity_tier = p.popularity_tier
```

**Output Table:**
| movie_key | movie_id | movie_name | language_key | genre_key | time_key | imdb_rating | vote_count |
|-----------|----------|------------|--------------|-----------|----------|-------------|------------|
| abc... | tt123 | Movie A | lang_key_1 | genre_key_1 | time_key_1 | 7.5 | 5000 |

**Why this matters:**
- **Deduplication:** No duplicate movies
- **Relationships:** All dimensions connected
- **Metrics:** All measurements in one place
- **Performance:** Optimized for analytics

---

## ✅ Data Quality & Testing

### **Tests in Silver Layer**

**File:** `models/staging/schema.yml`

```yaml
columns:
  - name: movie_id
    tests:
      - not_null      # Must have a value
      - unique        # No duplicates
      
  - name: imdb_rating
    tests:
      - dbt_utils.accepted_range:
          min_value: 0
          max_value: 10
          
  - name: language
    tests:
      - accepted_values:
          values: ['hindi', 'tamil', 'telugu', ...]
```

**What these tests do:**
- ✅ Ensure data quality
- ✅ Catch errors early
- ✅ Validate business rules
- ✅ Document expectations

### **Running Tests**

```bash
# Run all tests
dbt test

# Run tests for specific model
dbt test --select stg_movies
```

**Test Results:**
```
✅ 11/11 tests passed
```

---

## 🔑 Key Concepts Explained

### **1. Materialization**

**What is it?**
How dbt creates the model in Snowflake.

**Options:**
```yaml
materialized: table   # Creates a physical table (fast queries)
materialized: view    # Creates a view (saves storage)
```

**Our choice:**
- Silver: `table` (used by Gold layer, needs to be fast)
- Gold: `table` (used by Power BI, needs to be fast)

---

### **2. Refs and Sources**

**Source** - External data (Bronze layer)
```sql
{{ source('bronze', 'indian_movies_raw') }}
```

**Ref** - dbt model (Silver/Gold layer)
```sql
{{ ref('stg_movies') }}
```

**Why this matters:**
- dbt knows the execution order
- Automatic dependency management
- Easy refactoring

---

### **3. Surrogate Keys**

**What is it?**
A unique identifier created by us (not from source data).

**Example:**
```sql
MD5(language) AS language_key
```

**Why use it?**
- Stable across refreshes
- Independent of source changes
- Consistent format

---

### **4. Star Schema Benefits**

**Why not just use one big table?**

❌ **One Big Table:**
- Redundant data (language name repeated 13,529 times for Hindi)
- Slow queries
- Hard to maintain
- Large storage

✅ **Star Schema:**
- No redundancy (language name stored once)
- Fast queries (smaller fact table)
- Easy to maintain (update dimension once)
- Efficient storage

---

## 📊 The Complete Flow

```
BRONZE Layer (Snowflake)
    ↓
    indian_movies_raw (45,372 rows)
    - All VARCHAR columns
    - Raw, messy data
    
    ↓ dbt run --select staging
    
SILVER Layer (dbt)
    ↓
    stg_movies (~45,000 rows)
    - Proper data types
    - Cleaned values
    - Derived fields
    - Quality flags
    
    ↓ dbt run --select marts
    
GOLD Layer (dbt) - Star Schema
    ↓
    ├── dim_language (19 rows)
    ├── dim_genre (~100 rows)
    ├── dim_time (112 rows)
    ├── dim_rating (5 rows)
    ├── dim_popularity (5 rows)
    └── fct_movies (~43,000 rows)
    
    ↓
    
Power BI Dashboard
```

---

## 🎯 What You Achieved

### **Data Transformation:**
- ✅ Converted VARCHAR to proper types
- ✅ Cleaned 45,372 raw records
- ✅ Created 10+ derived fields
- ✅ Built quality flags

### **Data Modeling:**
- ✅ Designed star schema
- ✅ Created 5 dimension tables
- ✅ Created 1 fact table
- ✅ Established relationships

### **Data Quality:**
- ✅ Removed duplicates
- ✅ Validated data ranges
- ✅ Tested business rules
- ✅ 11/11 tests passed

### **Best Practices:**
- ✅ Version controlled SQL
- ✅ Documented models
- ✅ Modular design
- ✅ Production-ready code

---

## 🚀 Running the Pipeline

```bash
# Navigate to dbt project
cd D:\forge\boxoffice-cartel\03_dbt\boxoffice_cartel

# Install dependencies
dbt deps

# Test connection
dbt debug

# Run Silver layer
dbt run --select staging

# Run Gold layer
dbt run --select marts

# Run all tests
dbt test

# Generate documentation
dbt docs generate
dbt docs serve
```

---

## 💡 Key Takeaways

1. **dbt is SQL-based** - If you know SQL, you can use dbt
2. **Medallion Architecture** - Bronze → Silver → Gold is industry standard
3. **Star Schema** - Best for analytics and BI tools
4. **Testing is Built-in** - Data quality from day one
5. **Documentation is Automatic** - Self-documenting pipeline

---

## 📚 Further Learning

**Concepts to explore:**
- Incremental models (for large datasets)
- Snapshots (for tracking changes over time)
- Macros (reusable SQL functions)
- Seeds (CSV files as tables)
- Exposures (documenting BI dashboards)

---

**You've built a production-ready data transformation pipeline!** 🎉

This is the foundation for any modern data stack project.
