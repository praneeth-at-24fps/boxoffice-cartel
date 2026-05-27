# 🎬 BoxOffice CARTEL - Quick Reference

## 🚀 Quick Start Commands

### **dbt Commands**
```bash
# Navigate to dbt project
cd D:\forge\boxoffice-cartel\03_dbt\boxoffice_cartel

# Install packages
dbt deps

# Test connection
dbt debug

# Run all models
dbt run

# Run specific layer
dbt run --select staging    # Silver layer
dbt run --select marts      # Gold layer

# Run tests
dbt test

# Generate docs
dbt docs generate
dbt docs serve
```

---

## 📊 Data Pipeline Overview

```
Raw CSV (45,372 movies)
    ↓
BRONZE Layer (Snowflake)
    ↓ dbt
SILVER Layer (Cleaned & Typed)
    ↓ dbt
GOLD Layer (Star Schema)
    ↓
Power BI Dashboard
```

---

## 🗂️ Schema Reference

### **Bronze Layer**
- **Schema:** `BRONZE`
- **Table:** `INDIAN_MOVIES_RAW`
- **Rows:** 45,372
- **Type:** Raw VARCHAR data

### **Silver Layer**
- **Schema:** `SILVER_silver`
- **Table:** `STG_MOVIES`
- **Rows:** ~45,000
- **Type:** Cleaned with proper data types

### **Gold Layer**
- **Schema:** `SILVER_gold`
- **Tables:** 6 (5 dimensions + 1 fact)
- **Rows:** ~43,000 (fact table)
- **Type:** Star schema

---

## 📋 Table Details

| Table | Rows | Key Column | Purpose |
|-------|------|------------|---------|
| DIM_LANGUAGE | 19 | language_key | Languages & industries |
| DIM_GENRE | ~100 | genre_key | Genre categories |
| DIM_TIME | 112 | time_key | Years, decades, eras |
| DIM_RATING | 5 | rating_key | Rating categories |
| DIM_POPULARITY | 5 | popularity_key | Popularity tiers |
| FCT_MOVIES | ~43,000 | movie_key | Central fact table |

---

## 🔗 Key Relationships

```
FCT_MOVIES.language_key → DIM_LANGUAGE.language_key
FCT_MOVIES.genre_key → DIM_GENRE.genre_key
FCT_MOVIES.time_key → DIM_TIME.time_key
FCT_MOVIES.rating_key → DIM_RATING.rating_key
FCT_MOVIES.popularity_key → DIM_POPULARITY.popularity_key
```

---

## 📁 Project Structure

```
boxoffice-cartel/
├── 01_raw_data/
│   └── indian_cinema_complete.csv (45,372 movies)
├── 02_snowflake/
│   ├── setup_scripts/
│   │   └── 01_create_database.sql
│   └── bronze_layer/
│       ├── 02_create_bronze_tables.sql
│       └── 03_load_bronze_data.sql
├── 03_dbt/
│   └── boxoffice_cartel/
│       ├── dbt_project.yml
│       ├── models/
│       │   ├── sources.yml
│       │   ├── staging/
│       │   │   ├── stg_movies.sql
│       │   │   └── schema.yml
│       │   └── marts/
│       │       ├── dimensions/
│       │       │   ├── dim_language.sql
│       │       │   ├── dim_genre.sql
│       │       │   ├── dim_time.sql
│       │       │   ├── dim_rating.sql
│       │       │   └── dim_popularity.sql
│       │       ├── facts/
│       │       │   └── fct_movies.sql
│       │       └── schema.yml
│       └── profiles_template.yml
├── 04_powerbi/
│   └── POWER_BI_SETUP_GUIDE.md
└── 05_documentation/
    ├── STAR_SCHEMA_DESIGN.md
    └── DATA_QUALITY_ISSUES.md
```

---

## 🔍 Useful Queries

### **Check Row Counts**
```sql
SELECT 'Bronze' AS layer, COUNT(*) FROM BRONZE.INDIAN_MOVIES_RAW
UNION ALL
SELECT 'Silver', COUNT(*) FROM SILVER_silver.STG_MOVIES
UNION ALL
SELECT 'Gold', COUNT(*) FROM SILVER_gold.FCT_MOVIES;
```

### **Test Star Schema**
```sql
SELECT 
    f.movie_name,
    l.regional_industry,
    g.primary_genre,
    t.decade,
    r.rating_category,
    p.popularity_tier
FROM SILVER_gold.FCT_MOVIES f
JOIN SILVER_gold.DIM_LANGUAGE l ON f.language_key = l.language_key
JOIN SILVER_gold.DIM_GENRE g ON f.genre_key = g.genre_key
JOIN SILVER_gold.DIM_TIME t ON f.time_key = t.time_key
JOIN SILVER_gold.DIM_RATING r ON f.rating_key = r.rating_key
JOIN SILVER_gold.DIM_POPULARITY p ON f.popularity_key = p.popularity_key
LIMIT 10;
```

### **Language Statistics**
```sql
SELECT 
    language_name,
    regional_industry,
    total_movies,
    avg_rating
FROM SILVER_gold.DIM_LANGUAGE
ORDER BY total_movies DESC;
```

---

## 🎯 Power BI Connection

**Server:** `<your-account>.snowflakecomputing.com`  
**Warehouse:** `CARTEL_WH`  
**Database:** `BOXOFFICE_CARTEL`  
**Schema:** `SILVER_gold`  
**Tables:** All 6 tables

---

## ✅ Project Status

- ✅ Data Collection (45,372 movies)
- ✅ Snowflake Bronze Layer
- ✅ dbt Silver Layer
- ✅ dbt Gold Layer (Star Schema)
- 🔄 Power BI Dashboard (Next)

---

**Complete data pipeline ready for analytics!** 🚀
