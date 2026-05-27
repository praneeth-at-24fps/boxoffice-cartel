# 🎬 BoxOffice CARTEL - Star Schema Visual

## 📊 Star Schema Diagram

```
                    ┌─────────────────────┐
                    │   DIM_LANGUAGE      │
                    ├─────────────────────┤
                    │ language_key (PK)   │
                    │ language_code       │
                    │ language_name       │
                    │ language_category   │
                    │ regional_industry   │
                    └──────────┬──────────┘
                               │
                               │
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
        │                      │                      │
┌───────┴────────┐    ┌────────┴────────┐    ┌───────┴────────┐
│   DIM_GENRE    │    │   FCT_MOVIES    │    │   DIM_TIME     │
├────────────────┤    ├─────────────────┤    ├────────────────┤
│ genre_key (PK) │◄───┤ movie_key (PK)  │───►│ time_key (PK)  │
│ primary_genre  │    │ movie_id        │    │ year           │
│ genre_category │    │ movie_name      │    │ decade         │
│ is_multi_genre │    │                 │    │ era            │
└────────────────┘    │ language_key FK │    │ is_current     │
                      │ genre_key FK    │    └────────────────┘
                      │ time_key FK     │
                      │ rating_key FK   │
                      │ popularity_key  │
                      │                 │
                      │ imdb_rating     │
                      │ vote_count      │
                      │ duration_min    │
                      │ release_year    │
                      └────────┬────────┘
                               │
                ┌──────────────┼──────────────┐
                │              │              │
        ┌───────┴────────┐ ┌──┴──────────┐ ┌┴────────────────┐
        │  DIM_RATING    │ │DIM_POPULARITY│ │  (Future Dims)  │
        ├────────────────┤ ├──────────────┤ ├─────────────────┤
        │rating_key (PK) │ │popularity_key│ │ • DIM_DIRECTOR  │
        │rating_category │ │popularity_tier│ │ • DIM_ACTOR     │
        │rating_min      │ │vote_count_min│ │ • DIM_STUDIO    │
        │rating_max      │ │vote_count_max│ │ • DIM_BUDGET    │
        │quality_tier    │ │engagement_lvl│ └─────────────────┘
        └────────────────┘ └──────────────┘
```

---

## 📋 Quick Reference

### **Fact Table (1)**
- **FCT_MOVIES** - 45,372 rows (one per movie)

### **Dimension Tables (5)**
1. **DIM_LANGUAGE** - ~19 rows (one per language)
2. **DIM_GENRE** - ~50-100 rows (unique genres)
3. **DIM_TIME** - ~112 rows (1913-2024 years)
4. **DIM_RATING** - 4 rows (rating categories)
5. **DIM_POPULARITY** - 4 rows (popularity tiers)

---

## 🔢 Cardinality

```
DIM_LANGUAGE (19)     ──┐
                        │ Many-to-One
DIM_GENRE (100)       ──┤
                        ├──→ FCT_MOVIES (45,372)
DIM_TIME (112)        ──┤
                        │
DIM_RATING (4)        ──┤
                        │
DIM_POPULARITY (4)    ──┘
```

---

## 📊 Sample Data Flow

### **Bronze → Silver → Gold**

```
BRONZE.INDIAN_MOVIES_RAW
    ↓
    ↓ (dbt staging)
    ↓
SILVER.STG_MOVIES (cleaned)
    ↓
    ↓ (dbt marts)
    ↓
GOLD Layer:
├── DIM_LANGUAGE
├── DIM_GENRE
├── DIM_TIME
├── DIM_RATING
├── DIM_POPULARITY
└── FCT_MOVIES
```

---

## 🎯 Example Queries

### **1. Movies by Regional Industry**
```sql
SELECT 
    l.regional_industry,
    COUNT(*) as total_movies,
    AVG(f.imdb_rating) as avg_rating
FROM FCT_MOVIES f
JOIN DIM_LANGUAGE l ON f.language_key = l.language_key
GROUP BY l.regional_industry
ORDER BY total_movies DESC;
```

**Result:**
| regional_industry | total_movies | avg_rating |
|-------------------|--------------|------------|
| Bollywood | 13,529 | 6.2 |
| Kollywood | 5,527 | 6.0 |
| Mollywood | 5,506 | 6.1 |
| Tollywood | 4,987 | 6.3 |

---

### **2. Decade-wise Evolution**
```sql
SELECT 
    t.decade,
    t.era,
    COUNT(*) as movies,
    AVG(f.imdb_rating) as avg_rating
FROM FCT_MOVIES f
JOIN DIM_TIME t ON f.time_key = t.time_key
GROUP BY t.decade, t.era
ORDER BY t.decade;
```

---

### **3. Top Rated Popular Movies**
```sql
SELECT 
    f.movie_name,
    l.language_name,
    t.year,
    r.rating_category,
    p.popularity_tier,
    f.imdb_rating,
    f.vote_count
FROM FCT_MOVIES f
JOIN DIM_LANGUAGE l ON f.language_key = l.language_key
JOIN DIM_TIME t ON f.time_key = t.time_key
JOIN DIM_RATING r ON f.rating_key = r.rating_key
JOIN DIM_POPULARITY p ON f.popularity_key = p.popularity_key
WHERE r.rating_category = 'Excellent'
  AND p.popularity_tier = 'Very High'
ORDER BY f.imdb_rating DESC
LIMIT 20;
```

---

## 🚀 Power BI Dashboard Pages

Using this star schema, you can create:

### **Page 1: Overview**
- Total Movies KPI
- Movies by Language (Pie Chart)
- Yearly Trend (Line Chart)
- Top 10 Movies (Table)

### **Page 2: Language Analysis**
- Regional Industry Comparison (Bar Chart)
- Language Performance Matrix
- North vs South Analysis

### **Page 3: Time Analysis**
- Decade Evolution (Line Chart)
- Era Comparison (Column Chart)
- Year-over-Year Growth

### **Page 4: Quality & Popularity**
- Rating Distribution (Histogram)
- Popularity Tiers (Donut Chart)
- Quality vs Popularity Matrix

### **Page 5: Deep Dive**
- Genre Analysis
- Duration Trends
- Detailed Filters

---

## 💡 Design Principles

1. **Simplicity** - Easy to understand and query
2. **Performance** - Optimized for analytics
3. **Flexibility** - Easy to extend with new dimensions
4. **Business-Friendly** - Clear naming conventions

---

**This star schema is production-ready!** ⭐
