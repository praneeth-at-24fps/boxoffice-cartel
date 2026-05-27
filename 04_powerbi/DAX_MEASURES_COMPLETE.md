# 🎬 BoxOffice CARTEL - Complete DAX Measures Guide

## 📋 Table of Contents
1. [Setup: Create Measures Table](#setup-create-measures-table)
2. [Core Measures (Basic Metrics)](#core-measures-basic-metrics)
3. [Language Measures](#language-measures)
4. [Time Intelligence Measures](#time-intelligence-measures)
5. [Quality Measures](#quality-measures)
6. [Popularity Measures](#popularity-measures)
7. [Genre Measures](#genre-measures)
8. [Advanced Analytics Measures](#advanced-analytics-measures)
9. [Conditional Measures](#conditional-measures)
10. [Display Folders Organization](#display-folders-organization)

---

## Setup: Create Measures Table

### **Step 1: Create Dedicated Measures Table**

1. Open Power BI Desktop
2. Go to **Data** view (left sidebar)
3. Click **New Table** (Modeling tab)
4. Enter this DAX:

```dax
_Measures = {1}
```

5. Press **Enter**

> **Why?** This creates a dedicated table for all your measures, keeping them organized and separate from data tables.

---

## Core Measures (Basic Metrics)

### **1. Total Movies**
```dax
Total Movies = COUNTROWS(FCT_MOVIES)
```
**Purpose:** Count all movies in the fact table  
**Used in:** All pages, KPI cards  
**Display Folder:** `1. Core Metrics`

---

### **2. Average Rating**
```dax
Avg Rating = AVERAGE(FCT_MOVIES[imdb_rating])
```
**Purpose:** Calculate mean IMDb rating  
**Used in:** Page 1, Page 2, Page 3  
**Format:** Number, 1 decimal place  
**Display Folder:** `1. Core Metrics`

---

### **3. Total Votes**
```dax
Total Votes = SUM(FCT_MOVIES[vote_count])
```
**Purpose:** Sum of all votes across movies  
**Used in:** Page 2, Page 4  
**Format:** Whole number with thousands separator  
**Display Folder:** `1. Core Metrics`

---

### **4. Average Duration**
```dax
Avg Duration = AVERAGE(FCT_MOVIES[duration_minutes])
```
**Purpose:** Average movie length in minutes  
**Used in:** Page 2 KPI cards  
**Format:** Whole number + " min"  
**Display Folder:** `1. Core Metrics`

---

### **5. Total Languages**
```dax
Total Languages = DISTINCTCOUNT(DIM_LANGUAGE[language_name])
```
**Purpose:** Count unique languages  
**Used in:** Page 1 KPI card  
**Format:** Whole number  
**Display Folder:** `1. Core Metrics`

---

### **6. Total Genres**
```dax
Total Genres = DISTINCTCOUNT(DIM_GENRE[primary_genre])
```
**Purpose:** Count unique genres  
**Used in:** Optional analytics  
**Format:** Whole number  
**Display Folder:** `1. Core Metrics`

---

## Language Measures

### **7. Movies with Rating**
```dax
Movies with Rating = 
CALCULATE(
    COUNTROWS(FCT_MOVIES),
    NOT(ISBLANK(FCT_MOVIES[imdb_rating]))
)
```
**Purpose:** Count movies that have IMDb ratings  
**Used in:** Data quality analysis  
**Display Folder:** `2. Language & Regional`

---

### **8. Rating Percentage**
```dax
Rating % = 
DIVIDE(
    [Movies with Rating],
    [Total Movies],
    0
)
```
**Purpose:** Percentage of movies with ratings  
**Used in:** Quality metrics  
**Format:** Percentage, 1 decimal  
**Display Folder:** `2. Language & Regional`

---

### **9. Avg Rating (Selected Languages)**
```dax
Avg Rating (Selected) = 
VAR SelectedLanguages = VALUES(DIM_LANGUAGE[language_name])
RETURN
    CALCULATE(
        [Avg Rating],
        SelectedLanguages
    )
```
**Purpose:** Average rating for filtered languages  
**Used in:** Page 2 KPI cards  
**Display Folder:** `2. Language & Regional`

---

### **10. Top Language**
```dax
Top Language = 
VAR TopLangTable = 
    TOPN(
        1,
        SUMMARIZE(
            FCT_MOVIES,
            DIM_LANGUAGE[language_name],
            "MovieCount", [Total Movies]
        ),
        [MovieCount],
        DESC
    )
RETURN
    MAXX(TopLangTable, DIM_LANGUAGE[language_name])
```
**Purpose:** Identify language with most movies  
**Used in:** Insights text  
**Display Folder:** `2. Language & Regional`

---

## Time Intelligence Measures

### **11. Silent Era Movies**
```dax
Silent Era Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Silent Era"
)
```
**Purpose:** Count movies from Silent Era (1913-1939)  
**Used in:** Page 3 era cards  
**Display Folder:** `3. Time Intelligence`

---

### **12. Golden Age Movies**
```dax
Golden Age Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Golden Age"
)
```
**Purpose:** Count movies from Golden Age (1940-1969)  
**Used in:** Page 3 era cards  
**Display Folder:** `3. Time Intelligence`

---

### **13. Modern Era Movies**
```dax
Modern Era Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Modern Era"
)
```
**Purpose:** Count movies from Modern Era (1970-1999)  
**Used in:** Page 3 era cards  
**Display Folder:** `3. Time Intelligence`

---

### **14. Contemporary Movies**
```dax
Contemporary Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Contemporary"
)
```
**Purpose:** Count movies from Contemporary era (2000+)  
**Used in:** Page 3 era cards  
**Display Folder:** `3. Time Intelligence`

---

### **15. Decade Growth %**
```dax
Decade Growth % = 
VAR CurrentDecade = MAX(DIM_TIME[decade])
VAR PreviousDecade = CurrentDecade - 10
VAR CurrentCount = 
    CALCULATE(
        [Total Movies],
        DIM_TIME[decade] = CurrentDecade
    )
VAR PreviousCount = 
    CALCULATE(
        [Total Movies],
        DIM_TIME[decade] = PreviousDecade
    )
RETURN
    DIVIDE(CurrentCount - PreviousCount, PreviousCount, 0)
```
**Purpose:** Calculate growth rate between decades  
**Used in:** Page 3 growth indicator  
**Format:** Percentage, 0 decimals  
**Display Folder:** `3. Time Intelligence`

---

### **16. Recent Movies (Last 5 Years)**
```dax
Recent Movies = 
VAR CurrentYear = YEAR(TODAY())
VAR FiveYearsAgo = CurrentYear - 5
RETURN
    CALCULATE(
        [Total Movies],
        DIM_TIME[year] >= FiveYearsAgo
    )
```
**Purpose:** Count movies from last 5 years  
**Used in:** Page 3 recent trends  
**Display Folder:** `3. Time Intelligence`

---

### **17. Year-over-Year Growth**
```dax
YoY Growth % = 
VAR CurrentYear = MAX(DIM_TIME[year])
VAR PreviousYear = CurrentYear - 1
VAR CurrentYearMovies = 
    CALCULATE(
        [Total Movies],
        DIM_TIME[year] = CurrentYear
    )
VAR PreviousYearMovies = 
    CALCULATE(
        [Total Movies],
        DIM_TIME[year] = PreviousYear
    )
RETURN
    DIVIDE(
        CurrentYearMovies - PreviousYearMovies,
        PreviousYearMovies,
        0
    )
```
**Purpose:** Year-over-year growth rate  
**Used in:** Trend analysis  
**Format:** Percentage, 1 decimal  
**Display Folder:** `3. Time Intelligence`

---

## Quality Measures

### **18. Excellent Movies**
```dax
Excellent Movies = 
CALCULATE(
    [Total Movies],
    DIM_RATING[rating_category] = "Excellent"
)
```
**Purpose:** Count movies rated 8.0+  
**Used in:** Page 1 KPI, Page 4  
**Display Folder:** `4. Quality Metrics`

---

### **19. Good Movies**
```dax
Good Movies = 
CALCULATE(
    [Total Movies],
    DIM_RATING[rating_category] = "Good"
)
```
**Purpose:** Count movies rated 7.0-7.9  
**Used in:** Quality analysis  
**Display Folder:** `4. Quality Metrics`

---

### **20. Average Movies**
```dax
Average Movies = 
CALCULATE(
    [Total Movies],
    DIM_RATING[rating_category] = "Average"
)
```
**Purpose:** Count movies rated 5.0-6.9  
**Used in:** Quality distribution  
**Display Folder:** `4. Quality Metrics`

---

### **21. Poor Movies**
```dax
Poor Movies = 
CALCULATE(
    [Total Movies],
    DIM_RATING[rating_category] = "Poor"
)
```
**Purpose:** Count movies rated below 5.0  
**Used in:** Quality analysis  
**Display Folder:** `4. Quality Metrics`

---

### **22. Quality Score**
```dax
Quality Score = 
VAR ExcellentPct = DIVIDE([Excellent Movies], [Total Movies], 0)
VAR GoodPct = DIVIDE([Good Movies], [Total Movies], 0)
VAR AveragePct = DIVIDE([Average Movies], [Total Movies], 0)
RETURN
    (ExcellentPct * 100) + (GoodPct * 50) + (AveragePct * 25)
```
**Purpose:** Composite quality score (0-100)  
**Used in:** Page 4 gauge  
**Format:** Whole number  
**Display Folder:** `4. Quality Metrics`

---

### **23. Excellence Rate**
```dax
Excellence Rate = 
DIVIDE(
    [Excellent Movies],
    [Total Movies],
    0
)
```
**Purpose:** Percentage of excellent movies  
**Used in:** Quality benchmarking  
**Format:** Percentage, 1 decimal  
**Display Folder:** `4. Quality Metrics`

---

## Popularity Measures

### **24. Blockbusters**
```dax
Blockbusters = 
CALCULATE(
    [Total Movies],
    DIM_POPULARITY[popularity_tier] = "Very High",
    DIM_RATING[rating_category] IN {"Excellent", "Good"}
)
```
**Purpose:** High popularity + high quality movies  
**Used in:** Page 4 blockbuster card  
**Display Folder:** `5. Popularity Metrics`

---

### **25. Very High Popularity**
```dax
Very High Popularity = 
CALCULATE(
    [Total Movies],
    DIM_POPULARITY[popularity_tier] = "Very High"
)
```
**Purpose:** Movies with 10,000+ votes  
**Used in:** Popularity analysis  
**Display Folder:** `5. Popularity Metrics`

---

### **26. High Popularity**
```dax
High Popularity = 
CALCULATE(
    [Total Movies],
    DIM_POPULARITY[popularity_tier] = "High"
)
```
**Purpose:** Movies with 1,000-9,999 votes  
**Used in:** Popularity distribution  
**Display Folder:** `5. Popularity Metrics`

---

### **27. Average Votes per Movie**
```dax
Avg Votes per Movie = 
DIVIDE(
    [Total Votes],
    [Total Movies],
    0
)
```
**Purpose:** Mean vote count  
**Used in:** Engagement metrics  
**Format:** Whole number with separator  
**Display Folder:** `5. Popularity Metrics`

---

### **28. Engagement Score**
```dax
Engagement Score = 
VAR VeryHighPct = DIVIDE([Very High Popularity], [Total Movies], 0)
VAR HighPct = DIVIDE([High Popularity], [Total Movies], 0)
RETURN
    (VeryHighPct * 100) + (HighPct * 50)
```
**Purpose:** Composite engagement metric  
**Used in:** Analytics  
**Format:** Whole number  
**Display Folder:** `5. Popularity Metrics`

---

## Genre Measures

### **29. Top Genre**
```dax
Top Genre = 
VAR TopGenreTable = 
    TOPN(
        1,
        SUMMARIZE(
            FCT_MOVIES,
            DIM_GENRE[primary_genre],
            "MovieCount", [Total Movies]
        ),
        [MovieCount],
        DESC
    )
RETURN
    MAXX(TopGenreTable, DIM_GENRE[primary_genre])
```
**Purpose:** Most common genre  
**Used in:** Insights  
**Display Folder:** `6. Genre Metrics`

---

### **30. Drama Movies**
```dax
Drama Movies = 
CALCULATE(
    [Total Movies],
    DIM_GENRE[primary_genre] = "Drama"
)
```
**Purpose:** Count drama movies  
**Used in:** Genre analysis  
**Display Folder:** `6. Genre Metrics`

---

### **31. Action Movies**
```dax
Action Movies = 
CALCULATE(
    [Total Movies],
    DIM_GENRE[primary_genre] = "Action"
)
```
**Purpose:** Count action movies  
**Used in:** Genre analysis  
**Display Folder:** `6. Genre Metrics`

---

## Advanced Analytics Measures

### **32. Hidden Gems Count**
```dax
Hidden Gems = 
CALCULATE(
    [Total Movies],
    FCT_MOVIES[imdb_rating] >= 8.0,
    FCT_MOVIES[vote_count] < 1000
)
```
**Purpose:** High-rated, low-vote movies  
**Used in:** Page 4 hidden gems table  
**Display Folder:** `7. Advanced Analytics`

---

### **33. Underrated Movies**
```dax
Underrated Movies = 
CALCULATE(
    [Total Movies],
    FCT_MOVIES[imdb_rating] >= 7.5,
    DIM_POPULARITY[popularity_tier] IN {"Low", "No Data"}
)
```
**Purpose:** Good movies with low visibility  
**Used in:** Discovery features  
**Display Folder:** `7. Advanced Analytics`

---

### **34. Cult Classics**
```dax
Cult Classics = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] IN {"Silent Era", "Golden Age"},
    DIM_RATING[rating_category] = "Excellent"
)
```
**Purpose:** Old excellent movies  
**Used in:** Historical analysis  
**Display Folder:** `7. Advanced Analytics`

---

### **35. Modern Masterpieces**
```dax
Modern Masterpieces = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Contemporary",
    FCT_MOVIES[imdb_rating] >= 8.5,
    DIM_POPULARITY[popularity_tier] = "Very High"
)
```
**Purpose:** Recent acclaimed blockbusters  
**Used in:** Trend analysis  
**Display Folder:** `7. Advanced Analytics`

---

### **36. Rating Variance**
```dax
Rating Variance = 
VAR AvgRating = [Avg Rating]
VAR SumOfSquares = 
    SUMX(
        FCT_MOVIES,
        POWER(FCT_MOVIES[imdb_rating] - AvgRating, 2)
    )
VAR Count = [Total Movies]
RETURN
    DIVIDE(SumOfSquares, Count, 0)
```
**Purpose:** Rating distribution spread  
**Used in:** Statistical analysis  
**Format:** Number, 2 decimals  
**Display Folder:** `7. Advanced Analytics`

---

### **37. Median Rating**
```dax
Median Rating = 
MEDIAN(FCT_MOVIES[imdb_rating])
```
**Purpose:** Middle rating value  
**Used in:** Statistical comparison  
**Format:** Number, 1 decimal  
**Display Folder:** `7. Advanced Analytics`

---

## Conditional Measures

### **38. Selected Period Label**
```dax
Selected Period = 
VAR MinYear = MIN(DIM_TIME[year])
VAR MaxYear = MAX(DIM_TIME[year])
RETURN
    IF(
        MinYear = MaxYear,
        FORMAT(MinYear, "0"),
        FORMAT(MinYear, "0") & " - " & FORMAT(MaxYear, "0")
    )
```
**Purpose:** Display selected year range  
**Used in:** Dynamic titles  
**Display Folder:** `8. Conditional`

---

### **39. Context Label**
```dax
Context Label = 
VAR SelectedLangs = COUNTROWS(VALUES(DIM_LANGUAGE[language_name]))
VAR AllLangs = COUNTROWS(ALL(DIM_LANGUAGE[language_name]))
RETURN
    IF(
        SelectedLangs = AllLangs,
        "All Languages",
        IF(
            SelectedLangs = 1,
            SELECTEDVALUE(DIM_LANGUAGE[language_name]),
            FORMAT(SelectedLangs, "0") & " Languages Selected"
        )
    )
```
**Purpose:** Dynamic context description  
**Used in:** Card titles  
**Display Folder:** `8. Conditional`

---

### **40. Trend Indicator**
```dax
Trend Indicator = 
VAR Growth = [YoY Growth %]
RETURN
    SWITCH(
        TRUE(),
        Growth > 0.1, "📈 Growing",
        Growth < -0.1, "📉 Declining",
        "➡️ Stable"
    )
```
**Purpose:** Visual trend indicator  
**Used in:** Insights text  
**Display Folder:** `8. Conditional`

---

## Display Folders Organization

### **How to Organize Measures:**

1. Select a measure in the **Fields** pane
2. Go to **Measure tools** tab
3. In **Display folder** field, enter folder name
4. Press Enter

### **Folder Structure:**

```
_Measures
├── 1. Core Metrics (6 measures)
│   ├── Total Movies
│   ├── Avg Rating
│   ├── Total Votes
│   ├── Avg Duration
│   ├── Total Languages
│   └── Total Genres
├── 2. Language & Regional (4 measures)
│   ├── Movies with Rating
│   ├── Rating %
│   ├── Avg Rating (Selected)
│   └── Top Language
├── 3. Time Intelligence (7 measures)
│   ├── Silent Era Movies
│   ├── Golden Age Movies
│   ├── Modern Era Movies
│   ├── Contemporary Movies
│   ├── Decade Growth %
│   ├── Recent Movies
│   └── YoY Growth %
├── 4. Quality Metrics (6 measures)
│   ├── Excellent Movies
│   ├── Good Movies
│   ├── Average Movies
│   ├── Poor Movies
│   ├── Quality Score
│   └── Excellence Rate
├── 5. Popularity Metrics (5 measures)
│   ├── Blockbusters
│   ├── Very High Popularity
│   ├── High Popularity
│   ├── Avg Votes per Movie
│   └── Engagement Score
├── 6. Genre Metrics (3 measures)
│   ├── Top Genre
│   ├── Drama Movies
│   └── Action Movies
├── 7. Advanced Analytics (6 measures)
│   ├── Hidden Gems
│   ├── Underrated Movies
│   ├── Cult Classics
│   ├── Modern Masterpieces
│   ├── Rating Variance
│   └── Median Rating
└── 8. Conditional (3 measures)
    ├── Selected Period
    ├── Context Label
    └── Trend Indicator
```

---

## Quick Creation Checklist

### **Essential Measures (Create First):**
- [ ] Total Movies
- [ ] Avg Rating
- [ ] Total Votes
- [ ] Excellent Movies
- [ ] Total Languages

### **Page 1 Measures:**
- [ ] All Core Metrics
- [ ] Excellent Movies
- [ ] Total Languages

### **Page 2 Measures:**
- [ ] Avg Rating (Selected)
- [ ] Language measures
- [ ] Genre measures

### **Page 3 Measures:**
- [ ] All Era measures (4)
- [ ] Decade Growth %
- [ ] Recent Movies

### **Page 4 Measures:**
- [ ] Blockbusters
- [ ] Quality Score
- [ ] Hidden Gems
- [ ] All Popularity measures

---

## Formatting Quick Reference

| Measure Type | Format | Example |
|--------------|--------|---------|
| Count | Whole number, separator | 43,000 |
| Rating | Number, 1 decimal | 6.5 |
| Percentage | Percentage, 1 decimal | 45.2% |
| Duration | Whole number + " min" | 134 min |
| Growth | Percentage, 0 decimals | +45% |
| Score | Whole number | 72 |

---

## Testing Your Measures

### **Validation Queries:**

1. **Total Movies should equal:**
```
SELECT COUNT(*) FROM SILVER_gold.FCT_MOVIES
```

2. **Avg Rating should equal:**
```
SELECT AVG(imdb_rating) FROM SILVER_gold.FCT_MOVIES
```

3. **Excellent Movies should equal:**
```
SELECT COUNT(*) 
FROM SILVER_gold.FCT_MOVIES f
JOIN SILVER_gold.DIM_RATING r ON f.rating_key = r.rating_key
WHERE r.rating_category = 'Excellent'
```

---

## Next Steps

1. ✅ Create `_Measures` table
2. ✅ Add Core Measures (1-6)
3. ✅ Test basic measures
4. ✅ Add page-specific measures
5. ✅ Organize into display folders
6. ✅ Format each measure appropriately
7. ✅ Start building visuals!

---

**You now have 40 DAX measures ready to power your entire dashboard!** 🚀📊
