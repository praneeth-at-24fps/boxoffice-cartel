# 🎬 BoxOffice CARTEL - Data Warehouse Design

## 📊 Star Schema Architecture

### **Fact Table** (Measures/Metrics)
- **FCT_MOVIES** - Central fact table with movie performance metrics

### **Dimension Tables** (Descriptive Attributes)
1. **DIM_LANGUAGE** - Language details and categories
2. **DIM_GENRE** - Genre classifications
3. **DIM_TIME** - Date/year dimensions
4. **DIM_RATING** - Rating categories and tiers
5. **DIM_POPULARITY** - Popularity classifications

---

## 🎯 Detailed Schema Design

### **1. FCT_MOVIES** (Fact Table)
**Purpose:** Core metrics and measurements for each movie

```sql
FCT_MOVIES
├── movie_key (PK)              -- Surrogate key
├── movie_id                    -- IMDb ID (business key)
├── movie_name                  -- Movie title
│
├── Foreign Keys (Dimensions)
├── language_key (FK)           → DIM_LANGUAGE
├── genre_key (FK)              → DIM_GENRE
├── time_key (FK)               → DIM_TIME
├── rating_key (FK)             → DIM_RATING
├── popularity_key (FK)         → DIM_POPULARITY
│
├── Measures (Numeric Facts)
├── imdb_rating                 -- Rating (0-10)
├── vote_count                  -- Number of votes
├── duration_minutes            -- Movie length
├── release_year                -- Year released
│
└── Metadata
    ├── created_at
    └── updated_at
```

**Grain:** One row per movie

---

### **2. DIM_LANGUAGE** (Dimension)
**Purpose:** Language details and regional categorization

```sql
DIM_LANGUAGE
├── language_key (PK)           -- Surrogate key
├── language_code               -- e.g., 'hindi', 'tamil'
├── language_name               -- e.g., 'Hindi', 'Tamil'
├── language_category           -- North/South/East/West Indian
├── regional_industry           -- Bollywood/Tollywood/Kollywood
├── is_major_language           -- TRUE/FALSE
└── total_movies                -- Count of movies in this language
```

**Example Rows:**
| language_key | language_code | language_name | language_category | regional_industry |
|--------------|---------------|---------------|-------------------|-------------------|
| 1 | hindi | Hindi | North Indian | Bollywood |
| 2 | tamil | Tamil | South Indian | Kollywood |
| 3 | telugu | Telugu | South Indian | Tollywood |
| 4 | malayalam | Malayalam | South Indian | Mollywood |

---

### **3. DIM_GENRE** (Dimension)
**Purpose:** Genre classifications and categories

```sql
DIM_GENRE
├── genre_key (PK)              -- Surrogate key
├── primary_genre               -- Main genre
├── genre_category              -- Action/Drama/Comedy/etc.
├── is_multi_genre              -- TRUE/FALSE
└── genre_popularity_rank       -- 1-N ranking
```

**Example Rows:**
| genre_key | primary_genre | genre_category | is_multi_genre |
|-----------|---------------|----------------|----------------|
| 1 | Drama | Drama | FALSE |
| 2 | Action, Drama | Action | TRUE |
| 3 | Comedy | Comedy | FALSE |
| 4 | Romance, Drama | Romance | TRUE |

---

### **4. DIM_TIME** (Dimension)
**Purpose:** Time-based analysis (year, decade, era)

```sql
DIM_TIME
├── time_key (PK)               -- Surrogate key
├── year                        -- 1913-2024
├── decade                      -- 1910, 1920, ..., 2020
├── era                         -- Silent/Golden/Modern/Contemporary
├── era_start_year              -- Era start
├── era_end_year                -- Era end
├── is_current_decade           -- TRUE/FALSE
└── years_since_release         -- Calculated field
```

**Example Rows:**
| time_key | year | decade | era | is_current_decade |
|----------|------|--------|-----|-------------------|
| 1 | 1931 | 1930 | Silent Era | FALSE |
| 2 | 1950 | 1950 | Golden Age | FALSE |
| 3 | 1990 | 1990 | Modern Era | FALSE |
| 4 | 2020 | 2020 | Contemporary | TRUE |

**Era Definitions:**
- **Silent Era**: < 1940
- **Golden Age**: 1940-1969
- **Modern Era**: 1970-1999
- **Contemporary**: 2000+

---

### **5. DIM_RATING** (Dimension)
**Purpose:** Rating categorization and quality tiers

```sql
DIM_RATING
├── rating_key (PK)             -- Surrogate key
├── rating_category             -- Poor/Average/Good/Excellent
├── rating_min                  -- Min rating in category
├── rating_max                  -- Max rating in category
├── quality_tier                -- Low/Medium/High/Premium
└── is_critically_acclaimed     -- TRUE/FALSE (>= 8.0)
```

**Example Rows:**
| rating_key | rating_category | rating_min | rating_max | quality_tier |
|------------|-----------------|------------|------------|--------------|
| 1 | Poor | 0.0 | 3.9 | Low |
| 2 | Average | 4.0 | 5.9 | Medium |
| 3 | Good | 6.0 | 7.9 | High |
| 4 | Excellent | 8.0 | 10.0 | Premium |

---

### **6. DIM_POPULARITY** (Dimension)
**Purpose:** Popularity and audience engagement metrics

```sql
DIM_POPULARITY
├── popularity_key (PK)         -- Surrogate key
├── popularity_tier             -- Low/Medium/High/Very High
├── vote_count_min              -- Min votes in tier
├── vote_count_max              -- Max votes in tier
├── engagement_level            -- Niche/Moderate/Popular/Blockbuster
└── is_highly_popular           -- TRUE/FALSE (>= 10,000 votes)
```

**Example Rows:**
| popularity_key | popularity_tier | vote_count_min | vote_count_max | engagement_level |
|----------------|-----------------|----------------|----------------|------------------|
| 1 | Low | 0 | 99 | Niche |
| 2 | Medium | 100 | 999 | Moderate |
| 3 | High | 1,000 | 9,999 | Popular |
| 4 | Very High | 10,000 | 999,999 | Blockbuster |

---

## 🔗 Relationships

```
DIM_LANGUAGE ──┐
DIM_GENRE ─────┤
DIM_TIME ──────┼──→ FCT_MOVIES (Star Schema)
DIM_RATING ────┤
DIM_POPULARITY ┘
```

**Join Example:**
```sql
SELECT 
    f.movie_name,
    l.language_name,
    l.regional_industry,
    g.primary_genre,
    t.decade,
    t.era,
    r.rating_category,
    p.popularity_tier,
    f.imdb_rating,
    f.vote_count
FROM FCT_MOVIES f
JOIN DIM_LANGUAGE l ON f.language_key = l.language_key
JOIN DIM_GENRE g ON f.genre_key = g.genre_key
JOIN DIM_TIME t ON f.time_key = t.time_key
JOIN DIM_RATING r ON f.rating_key = r.rating_key
JOIN DIM_POPULARITY p ON f.popularity_key = p.popularity_key
WHERE t.decade = 2020
  AND l.regional_industry = 'Bollywood';
```

---

## 📊 Analytics Use Cases

### **1. Language Performance Analysis**
```sql
SELECT 
    l.regional_industry,
    COUNT(*) as total_movies,
    AVG(f.imdb_rating) as avg_rating,
    SUM(f.vote_count) as total_votes
FROM FCT_MOVIES f
JOIN DIM_LANGUAGE l ON f.language_key = l.language_key
GROUP BY l.regional_industry;
```

### **2. Decade-wise Trends**
```sql
SELECT 
    t.decade,
    t.era,
    COUNT(*) as movies_released,
    AVG(f.imdb_rating) as avg_rating
FROM FCT_MOVIES f
JOIN DIM_TIME t ON f.time_key = t.time_key
GROUP BY t.decade, t.era
ORDER BY t.decade;
```

### **3. Top Movies by Rating & Popularity**
```sql
SELECT 
    f.movie_name,
    l.language_name,
    r.rating_category,
    p.popularity_tier,
    f.imdb_rating,
    f.vote_count
FROM FCT_MOVIES f
JOIN DIM_LANGUAGE l ON f.language_key = l.language_key
JOIN DIM_RATING r ON f.rating_key = r.rating_key
JOIN DIM_POPULARITY p ON f.popularity_key = p.popularity_key
WHERE r.rating_category = 'Excellent'
  AND p.popularity_tier IN ('High', 'Very High')
ORDER BY f.imdb_rating DESC, f.vote_count DESC
LIMIT 100;
```

---

## 🎯 Benefits of This Design

### **1. Performance**
- ✅ Optimized for analytical queries
- ✅ Denormalized dimensions (fast joins)
- ✅ Pre-calculated aggregates

### **2. Flexibility**
- ✅ Easy to add new dimensions
- ✅ Support for complex analytics
- ✅ Slice and dice by any dimension

### **3. Business Understanding**
- ✅ Clear separation of facts vs. dimensions
- ✅ Business-friendly naming
- ✅ Self-documenting structure

### **4. Scalability**
- ✅ Can handle millions of movies
- ✅ Efficient storage
- ✅ Fast query performance

---

## 📈 Power BI Integration

This star schema is **perfect for Power BI**:

1. **Auto-detect relationships** between fact and dimensions
2. **DAX measures** work efficiently with star schema
3. **Slicers** map directly to dimensions
4. **Drill-down** capabilities built-in

---

## 🚀 Implementation in dbt

```
dbt/models/
├── staging/
│   └── stg_movies.sql              ← Clean Bronze data
│
└── marts/
    ├── dim_language.sql            ← Language dimension
    ├── dim_genre.sql               ← Genre dimension
    ├── dim_time.sql                ← Time dimension
    ├── dim_rating.sql              ← Rating dimension
    ├── dim_popularity.sql          ← Popularity dimension
    └── fct_movies.sql              ← Fact table (joins all)
```

---

**This is a production-ready star schema design!** ⭐
