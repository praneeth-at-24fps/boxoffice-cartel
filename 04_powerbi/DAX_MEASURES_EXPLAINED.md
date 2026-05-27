# 🎬 BoxOffice CARTEL - DAX Measures Explained

## Complete Guide with Business Context & Technical Details

This guide explains each of the 15 essential DAX measures in detail, including:
- **What it does** (business purpose)
- **How it works** (DAX explanation)
- **Where to use it** (dashboard pages)
- **Expected values** (what you should see)
- **Common issues** (troubleshooting)

---

## Table of Contents

### Page 1 - Executive Overview
1. [Total Movies](#1-total-movies)
2. [Avg Rating](#2-avg-rating)
3. [Total Languages](#3-total-languages)
4. [Excellent Movies](#4-excellent-movies)

### Page 2 - Regional Industries
5. [Total Votes](#5-total-votes)
6. [Avg Duration](#6-avg-duration)

### Page 3 - Time Intelligence
7. [Silent Era Movies](#7-silent-era-movies)
8. [Golden Age Movies](#8-golden-age-movies)
9. [Modern Era Movies](#9-modern-era-movies)
10. [Contemporary Movies](#10-contemporary-movies)
11. [Decade Growth %](#11-decade-growth-)

### Page 4 - Quality & Discovery
12. [Blockbusters](#12-blockbusters)
13. [Quality Score](#13-quality-score)
14. [Hidden Gems](#14-hidden-gems)

### Shared - All Pages
15. [Movies with Rating](#15-movies-with-rating)

---

# Page 1 - Executive Overview

## 1. Total Movies

### **Business Purpose**
Counts the total number of movies in your dataset. This is your primary KPI showing the scale of Indian cinema data you're analyzing.

### **DAX Formula**
```dax
Total Movies = COUNTROWS(FCT_MOVIES)
```

### **How It Works**

**Function Breakdown:**
- `COUNTROWS()` - Counts the number of rows in a table
- `FCT_MOVIES` - Your fact table containing all movie records

**What happens:**
1. Power BI looks at the FCT_MOVIES table
2. Counts every row (each row = 1 movie)
3. Returns the total count

**Context-aware:**
- If you filter by language (e.g., Hindi), it counts only Hindi movies
- If you filter by year (e.g., 2020), it counts only 2020 movies
- Respects all slicers and filters on the page

### **Expected Value**
- **Full dataset:** ~46,093 movies
- **Hindi only:** ~15,000 movies
- **2020 only:** ~2,000-3,000 movies

### **Where to Use**
- Page 1: Main KPI card
- Page 2: Language comparison cards
- Page 3: Era comparison cards
- Page 4: Quality analysis

### **Format**
- Type: Whole number
- Separator: Comma (,)
- Example: `46,093`

### **Common Issues**

**Issue:** Shows blank or zero
- **Cause:** No data loaded or all filtered out
- **Fix:** Check data connection, remove filters

**Issue:** Number seems wrong
- **Cause:** Duplicate rows in fact table
- **Fix:** Verify data quality in Snowflake

---

## 2. Avg Rating

### **Business Purpose**
Calculates the average IMDb rating across all movies. This tells you the overall quality perception of Indian cinema.

### **DAX Formula**
```dax
Avg Rating = AVERAGE(FCT_MOVIES[imdb_rating])
```

### **How It Works**

**Function Breakdown:**
- `AVERAGE()` - Calculates arithmetic mean
- `FCT_MOVIES[imdb_rating]` - Column containing IMDb ratings (0-10 scale)

**What happens:**
1. Power BI sums all imdb_rating values
2. Divides by the count of non-blank ratings
3. Returns the average

**Important Notes:**
- Automatically ignores blank/null ratings
- Weighted equally (each movie counts the same)
- Not weighted by popularity or votes

### **Expected Value**
- **Full dataset:** ~6.2 - 6.5 out of 10
- **Excellent category:** ~8.5 - 9.0
- **Recent movies (2020+):** ~6.0 - 6.3

### **Where to Use**
- Page 1: Main KPI card
- Page 2: Language performance comparison
- Page 3: Timeline trend analysis
- Page 4: Quality benchmarking

### **Format**
- Type: Decimal number
- Decimals: 1
- Example: `6.2`

### **Business Insights**
- **6.0-6.5:** Typical range for large movie datasets
- **Above 7.0:** High-quality selection or filter applied
- **Below 5.0:** Low-quality selection or data issue

### **Common Issues**

**Issue:** Shows 0.0 or blank
- **Cause:** All ratings are null in filtered data
- **Fix:** Check if imdb_rating column has data

**Issue:** Shows 10.0 or unrealistic value
- **Cause:** Data quality issue or single movie selected
- **Fix:** Verify data in Snowflake, check filters

---

## 3. Total Languages

### **Business Purpose**
Counts how many unique languages are represented in your dataset. Shows the linguistic diversity of Indian cinema.

### **DAX Formula**
```dax
Total Languages = DISTINCTCOUNT(DIM_LANGUAGE[language_name])
```

### **How It Works**

**Function Breakdown:**
- `DISTINCTCOUNT()` - Counts unique values only
- `DIM_LANGUAGE[language_name]` - Dimension table with language names

**What happens:**
1. Power BI looks at all movies in current filter context
2. Finds which languages they belong to (via relationship)
3. Counts only unique language names
4. Returns the count

**Why use dimension table?**
- More accurate than counting from fact table
- Respects star schema design
- Handles many-to-one relationships correctly

### **Expected Value**
- **Full dataset:** 19 languages
- **Bollywood filter:** 1 language (Hindi)
- **South Indian filter:** 4-5 languages (Tamil, Telugu, Malayalam, Kannada)

### **Where to Use**
- Page 1: KPI card showing diversity
- Page 2: Regional comparison context

### **Format**
- Type: Whole number
- No separator needed (small number)
- Example: `19`

### **Business Insights**
- **19 languages:** Shows India's rich linguistic cinema landscape
- **Top 3:** Hindi, Tamil, Telugu dominate production
- **Long tail:** Many regional languages with smaller outputs

### **Common Issues**

**Issue:** Shows 1 when expecting more
- **Cause:** Language filter applied
- **Fix:** This is correct behavior - shows filtered count

**Issue:** Shows 0
- **Cause:** No relationship between fact and dimension
- **Fix:** Check relationships in Model view

---

## 4. Excellent Movies

### **Business Purpose**
Counts movies rated 8.0 or higher on IMDb. This is your "quality benchmark" - movies that audiences truly loved.

### **DAX Formula**
```dax
Excellent Movies = 
CALCULATE(
    [Total Movies],
    DIM_RATING[rating_category] = "Excellent"
)
```

### **How It Works**

**Function Breakdown:**
- `CALCULATE()` - Modifies filter context
- `[Total Movies]` - Base measure we created earlier
- `DIM_RATING[rating_category] = "Excellent"` - Filter condition

**What happens:**
1. Takes the Total Movies measure
2. Applies additional filter: only "Excellent" category
3. Counts movies that meet this criteria
4. Returns the count

**Why use CALCULATE?**
- Allows measure to work with existing filters
- Adds new filter on top of current context
- Reuses Total Movies logic (DRY principle)

**What is "Excellent"?**
- Defined in your dbt model (DIM_RATING table)
- Movies with imdb_rating >= 8.0
- Top ~5% of all movies

### **Expected Value**
- **Full dataset:** ~2,225 movies (4.8% of total)
- **Hindi only:** ~800-900 movies
- **Recent years:** Lower count (fewer movies, recency bias)

### **Where to Use**
- Page 1: Quality KPI card
- Page 4: Excellence analysis
- Page 4: Blockbuster calculation (component)

### **Format**
- Type: Whole number
- Separator: Comma
- Example: `2,225`

### **Business Insights**
- **~5% excellent:** Normal distribution for ratings
- **Higher %:** Quality-focused language/era
- **Lower %:** Mass-market production focus

### **Common Issues**

**Issue:** Shows 0 or very low
- **Cause:** Filter excluding high-rated movies
- **Fix:** Check year/language filters

**Issue:** Equals Total Movies
- **Cause:** Rating category filter set to "Excellent"
- **Fix:** This is correct - all visible movies are excellent

---

# Page 2 - Regional Industries

## 5. Total Votes

### **Business Purpose**
Sums all IMDb votes across movies. This measures audience engagement and popularity - more votes = more people watched and rated.

### **DAX Formula**
```dax
Total Votes = SUM(FCT_MOVIES[vote_count])
```

### **How It Works**

**Function Breakdown:**
- `SUM()` - Adds up all values
- `FCT_MOVIES[vote_count]` - Number of IMDb votes per movie

**What happens:**
1. Power BI looks at all movies in current context
2. Adds up the vote_count for each movie
3. Returns the total

**Context examples:**
- All movies: Sum of all votes
- Hindi movies: Sum of votes for Hindi movies only
- 2020 movies: Sum of votes for 2020 movies only

### **Expected Value**
- **Full dataset:** ~50-100 million votes
- **Hindi movies:** ~30-40 million (highest engagement)
- **Single movie:** 100 to 500,000+ votes

### **Where to Use**
- Page 2: Language performance matrix
- Page 4: Popularity analysis
- Page 4: Blockbuster identification

### **Format**
- Type: Whole number
- Separator: Comma
- Example: `75,234,567`

### **Business Insights**
- **High votes:** Popular, mainstream cinema
- **Low votes:** Niche, regional, or older films
- **Vote distribution:** Hindi > Tamil > Telugu typically

### **Common Issues**

**Issue:** Shows 0
- **Cause:** No vote data or all nulls
- **Fix:** Check vote_count column in data

**Issue:** Unrealistically high
- **Cause:** Possible data duplication
- **Fix:** Verify fact table has no duplicates

---

## 6. Avg Duration

### **Business Purpose**
Calculates average movie length in minutes. Shows typical runtime for different languages, eras, or genres.

### **DAX Formula**
```dax
Avg Duration = AVERAGE(FCT_MOVIES[duration_minutes])
```

### **How It Works**

**Function Breakdown:**
- `AVERAGE()` - Calculates mean value
- `FCT_MOVIES[duration_minutes]` - Movie length in minutes

**What happens:**
1. Sums all duration values in current context
2. Divides by count of non-blank durations
3. Returns average in minutes

**Ignores:**
- Null/blank durations
- Zero values (if any)

### **Expected Value**
- **Full dataset:** ~130-140 minutes
- **Hindi movies:** ~140-150 minutes (longer, intermission culture)
- **Modern era:** ~120-130 minutes (shorter attention spans)
- **Silent era:** ~60-90 minutes (technology limitations)

### **Where to Use**
- Page 2: Language comparison KPI
- Page 3: Era comparison (shows evolution)

### **Format**
- Type: Whole number
- Suffix: " min"
- Example: `134 min`

### **Business Insights**
- **Indian cinema:** Typically longer than Hollywood (~120 min)
- **Bollywood:** Longest (songs, dance, intermission)
- **Trend:** Decreasing over time (OTT influence)

### **Common Issues**

**Issue:** Shows 0 or blank
- **Cause:** No duration data
- **Fix:** Check duration_minutes column

**Issue:** Shows 1000+ minutes
- **Cause:** Data quality issue (duration in seconds not minutes)
- **Fix:** Verify data transformation in dbt

---

# Page 3 - Time Intelligence

## 7. Silent Era Movies

### **Business Purpose**
Counts movies from the Silent Era (1913-1939). Shows the birth and early growth of Indian cinema.

### **DAX Formula**
```dax
Silent Era Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Silent Era"
)
```

### **How It Works**

**Function Breakdown:**
- `CALCULATE()` - Modifies filter context
- `[Total Movies]` - Base measure
- `DIM_TIME[era] = "Silent Era"` - Filter for this specific era

**What happens:**
1. Takes Total Movies measure
2. Filters to only Silent Era (1913-1939)
3. Counts movies in that period
4. Returns count

**Era Definition:**
- Defined in DIM_TIME dimension table
- Years: 1913-1939
- Characteristics: No synchronized sound, title cards

### **Expected Value**
- **Full dataset:** ~50-200 movies
- **Lowest count** among all eras (oldest, many lost)
- **Mostly:** Early Indian cinema pioneers

### **Where to Use**
- Page 3: Era comparison card
- Page 3: Historical timeline analysis

### **Format**
- Type: Whole number
- Separator: Comma
- Example: `127`

### **Business Insights**
- **Small number:** Many silent films lost or not digitized
- **Historical value:** Foundation of Indian cinema
- **Data limitation:** IMDb bias toward preserved films

### **Common Issues**

**Issue:** Shows 0
- **Cause:** No movies from 1913-1939 in dataset
- **Fix:** Normal if dataset focuses on modern cinema

**Issue:** Shows same as Total Movies
- **Cause:** Era filter applied to page
- **Fix:** Correct behavior

---

## 8. Golden Age Movies

### **Business Purpose**
Counts movies from the Golden Age (1940-1969). The era of classic Indian cinema, iconic filmmakers, and establishment of major industries.

### **DAX Formula**
```dax
Golden Age Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Golden Age"
)
```

### **How It Works**

**Same pattern as Silent Era:**
- Filters Total Movies to Golden Age period
- Years: 1940-1969
- Includes post-independence boom

**Era Characteristics:**
- Introduction of sound (talkies)
- Establishment of Bollywood, Tollywood, Kollywood
- Iconic directors: Satyajit Ray, Guru Dutt, etc.

### **Expected Value**
- **Full dataset:** ~1,000-2,000 movies
- **Higher than Silent Era** (more production)
- **Lower than Modern/Contemporary** (industry still growing)

### **Where to Use**
- Page 3: Era comparison card
- Page 3: Quality comparison (often high-rated classics)

### **Format**
- Type: Whole number
- Separator: Comma
- Example: `1,456`

### **Business Insights**
- **Classic cinema:** Many highly-rated films
- **Cultural impact:** Foundation of modern Indian cinema
- **Preservation:** Better preserved than Silent Era

---

## 9. Modern Era Movies

### **Business Purpose**
Counts movies from the Modern Era (1970-1999). Period of commercial cinema growth, masala films, and industry expansion.

### **DAX Formula**
```dax
Modern Era Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Modern Era"
)
```

### **How It Works**

**Same pattern:**
- Filters to 1970-1999
- Captures 30 years of rapid growth

**Era Characteristics:**
- Commercial cinema boom
- Rise of superstars (Amitabh Bachchan, Rajinikanth)
- VHS/VCR distribution revolution

### **Expected Value**
- **Full dataset:** ~8,000-12,000 movies
- **Significant jump** from Golden Age
- **All languages:** Expansion across regions

### **Where to Use**
- Page 3: Era comparison
- Page 3: Growth trend analysis

### **Format**
- Type: Whole number
- Separator: Comma
- Example: `10,234`

### **Business Insights**
- **Mass production:** Industry matured
- **Commercial focus:** More quantity, varied quality
- **Regional growth:** South Indian cinema expanded

---

## 10. Contemporary Movies

### **Business Purpose**
Counts movies from Contemporary era (2000-2024). Modern Indian cinema with digital technology, multiplexes, and OTT platforms.

### **DAX Formula**
```dax
Contemporary Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Contemporary"
)
```

### **How It Works**

**Same pattern:**
- Filters to 2000-2024
- Most recent 24 years

**Era Characteristics:**
- Digital filmmaking
- Multiplex culture
- OTT platforms (Netflix, Amazon Prime)
- Pan-India releases

### **Expected Value**
- **Full dataset:** ~30,000-35,000 movies
- **Largest count** (most productive era)
- **75%+ of total** movies

### **Where to Use**
- Page 3: Era comparison
- Page 3: Recent trends analysis

### **Format**
- Type: Whole number
- Separator: Comma
- Example: `32,876`

### **Business Insights**
- **Explosion in production:** Digital democratization
- **Quality variation:** Wide range from art films to commercial
- **Data completeness:** Best documented era

---

## 11. Decade Growth %

### **Business Purpose**
Calculates percentage growth in movie production from one decade to the next. Shows industry expansion or contraction trends.

### **DAX Formula**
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

### **How It Works**

**Step-by-step breakdown:**

**1. Find Current Decade:**
```dax
VAR CurrentDecade = MAX(DIM_TIME[decade])
```
- Gets the latest decade in current filter context
- Example: If viewing 2020s, CurrentDecade = 2020

**2. Calculate Previous Decade:**
```dax
VAR PreviousDecade = CurrentDecade - 10
```
- Subtracts 10 years
- Example: 2020 - 10 = 2010

**3. Count Current Decade Movies:**
```dax
VAR CurrentCount = 
    CALCULATE(
        [Total Movies],
        DIM_TIME[decade] = CurrentDecade
    )
```
- Counts movies in current decade
- Example: 2020s = 5,000 movies

**4. Count Previous Decade Movies:**
```dax
VAR PreviousCount = 
    CALCULATE(
        [Total Movies],
        DIM_TIME[decade] = PreviousDecade
    )
```
- Counts movies in previous decade
- Example: 2010s = 8,000 movies

**5. Calculate Growth Rate:**
```dax
RETURN DIVIDE(CurrentCount - PreviousCount, PreviousCount, 0)
```
- Formula: (Current - Previous) / Previous
- Example: (5,000 - 8,000) / 8,000 = -37.5%
- `DIVIDE()` handles division by zero (returns 0)

### **Expected Value**
- **1920s-1950s:** +100% to +500% (rapid growth)
- **1960s-1990s:** +20% to +50% (steady growth)
- **2000s-2010s:** +50% to +100% (digital boom)
- **2020s:** -20% to -40% (COVID impact, incomplete decade)

### **Where to Use**
- Page 3: Growth indicator card
- Page 3: Decade heatmap

### **Format**
- Type: Percentage
- Decimals: 0
- Example: `+45%` or `-12%`

### **Business Insights**
- **Positive growth:** Industry expansion
- **Negative growth:** Contraction or incomplete data
- **2020s negative:** COVID-19 impact + incomplete decade

### **Common Issues**

**Issue:** Shows 0%
- **Cause:** No previous decade data or equal counts
- **Fix:** Check if previous decade exists in data

**Issue:** Shows -100%
- **Cause:** No movies in current decade
- **Fix:** Verify decade filter and data

**Issue:** Shows very high % (>500%)
- **Cause:** Previous decade had very few movies
- **Fix:** Normal for early cinema eras

---

# Page 4 - Quality & Discovery

## 12. Blockbusters

### **Business Purpose**
Identifies movies that are both highly popular (Very High votes) AND highly rated (Excellent or Good). These are the true commercial + critical successes.

### **DAX Formula**
```dax
Blockbusters = 
CALCULATE(
    [Total Movies],
    DIM_POPULARITY[popularity_tier] = "Very High",
    DIM_RATING[rating_category] IN {"Excellent", "Good"}
)
```

### **How It Works**

**Function Breakdown:**
- `CALCULATE()` - Applies multiple filters
- `[Total Movies]` - Base measure
- Two filter conditions (both must be true):
  1. `DIM_POPULARITY[popularity_tier] = "Very High"` - High engagement
  2. `DIM_RATING[rating_category] IN {"Excellent", "Good"}` - High quality

**What happens:**
1. Filters to Very High popularity (10,000+ votes)
2. AND filters to Excellent (8.0+) or Good (7.0-7.9) ratings
3. Counts movies meeting BOTH criteria
4. Returns count

**Why both conditions?**
- **Popularity alone:** Could include bad movies with many votes
- **Rating alone:** Could include obscure gems with few votes
- **Both together:** True blockbusters - widely watched AND loved

### **Expected Value**
- **Full dataset:** ~500-800 movies
- **~1-2%** of total movies
- **Hindi dominance:** ~60-70% are Hindi films

### **Where to Use**
- Page 4: Blockbuster spotlight card
- Page 4: Success analysis

### **Format**
- Type: Whole number
- Separator: Comma
- Example: `687`

### **Business Insights**
- **Rare achievement:** Only ~1-2% are blockbusters
- **Commercial success:** High votes = wide release
- **Critical success:** High rating = quality content
- **Examples:** 3 Idiots, Dangal, Baahubali

### **Common Issues**

**Issue:** Shows 0
- **Cause:** No movies meet both criteria in filter
- **Fix:** Check if filters are too restrictive

**Issue:** Shows same as Excellent Movies
- **Cause:** All excellent movies have high popularity
- **Fix:** Unlikely but possible with certain filters

---

## 13. Quality Score

### **Business Purpose**
Creates a composite quality metric (0-100 scale) that weights different rating categories. Higher score = better overall quality distribution.

### **DAX Formula**
```dax
Quality Score = 
VAR ExcellentPct = DIVIDE([Excellent Movies], [Total Movies], 0)
VAR GoodPct = DIVIDE(
    CALCULATE([Total Movies], DIM_RATING[rating_category] = "Good"),
    [Total Movies],
    0
)
VAR AveragePct = DIVIDE(
    CALCULATE([Total Movies], DIM_RATING[rating_category] = "Average"),
    [Total Movies],
    0
)
RETURN
    (ExcellentPct * 100) + (GoodPct * 50) + (AveragePct * 25)
```

### **How It Works**

**Step-by-step breakdown:**

**1. Calculate Excellent Percentage:**
```dax
VAR ExcellentPct = DIVIDE([Excellent Movies], [Total Movies], 0)
```
- Divides excellent count by total
- Example: 2,225 / 46,093 = 0.048 (4.8%)

**2. Calculate Good Percentage:**
```dax
VAR GoodPct = DIVIDE(
    CALCULATE([Total Movies], DIM_RATING[rating_category] = "Good"),
    [Total Movies],
    0
)
```
- Counts Good movies (7.0-7.9 rating)
- Divides by total
- Example: 12,000 / 46,093 = 0.26 (26%)

**3. Calculate Average Percentage:**
```dax
VAR AveragePct = DIVIDE(
    CALCULATE([Total Movies], DIM_RATING[rating_category] = "Average"),
    [Total Movies],
    0
)
```
- Counts Average movies (5.0-6.9 rating)
- Divides by total
- Example: 28,000 / 46,093 = 0.61 (61%)

**4. Calculate Weighted Score:**
```dax
RETURN (ExcellentPct * 100) + (GoodPct * 50) + (AveragePct * 25)
```
- **Excellent:** Full points (100)
- **Good:** Half points (50)
- **Average:** Quarter points (25)
- **Poor:** No points (0)

**Example calculation:**
- Excellent: 4.8% × 100 = 4.8 points
- Good: 26% × 50 = 13.0 points
- Average: 61% × 25 = 15.25 points
- **Total:** 4.8 + 13.0 + 15.25 = **33.05**

### **Expected Value**
- **Full dataset:** ~30-35 points
- **High-quality language:** ~40-50 points
- **Low-quality selection:** ~15-25 points
- **Maximum possible:** 100 (all excellent)
- **Minimum possible:** 0 (all poor)

### **Where to Use**
- Page 4: Quality gauge visual
- Page 4: Language quality comparison

### **Format**
- Type: Whole number
- No decimals
- Example: `33`

### **Business Insights**
- **30-35:** Typical for large datasets
- **Above 40:** Quality-focused production
- **Below 25:** Mass-market focus
- **Score trend:** Can show quality improvement over time

### **Common Issues**

**Issue:** Shows 0
- **Cause:** All movies are Poor category
- **Fix:** Check rating distribution

**Issue:** Shows 100
- **Cause:** All movies are Excellent
- **Fix:** Verify filters aren't too restrictive

---

## 14. Hidden Gems

### **Business Purpose**
Discovers high-quality movies (8.0+ rating) that haven't received much attention (< 1,000 votes). These are underrated masterpieces worth discovering.

### **DAX Formula**
```dax
Hidden Gems = 
CALCULATE(
    [Total Movies],
    FCT_MOVIES[imdb_rating] >= 8.0,
    FCT_MOVIES[vote_count] < 1000
)
```

### **How It Works**

**Function Breakdown:**
- `CALCULATE()` - Applies filters
- `[Total Movies]` - Base measure
- Two conditions (both must be true):
  1. `FCT_MOVIES[imdb_rating] >= 8.0` - High quality
  2. `FCT_MOVIES[vote_count] < 1000` - Low visibility

**What happens:**
1. Filters to movies with rating 8.0 or higher
2. AND filters to movies with less than 1,000 votes
3. Counts movies meeting both criteria
4. Returns count

**Why these thresholds?**
- **8.0 rating:** Excellent quality (top 5%)
- **< 1,000 votes:** Limited audience reach
- **Combination:** Great movies that deserve more attention

### **Expected Value**
- **Full dataset:** ~200-400 movies
- **Regional languages:** Higher count (less mainstream)
- **Older films:** Higher count (forgotten classics)

### **Where to Use**
- Page 4: Hidden gems table
- Page 4: Discovery recommendations

### **Format**
- Type: Whole number
- Separator: Comma
- Example: `287`

### **Business Insights**
- **Discovery opportunity:** Great content, low awareness
- **Regional cinema:** Often has hidden gems
- **Art films:** High quality, niche audience
- **Older classics:** Forgotten masterpieces

### **Use Cases:**
- Recommendation engines
- Film festival curation
- OTT platform discovery features
- Film critic research

### **Common Issues**

**Issue:** Shows 0
- **Cause:** All high-rated movies are popular
- **Fix:** Normal for mainstream-focused datasets

**Issue:** Very high count (>1000)
- **Cause:** Dataset has many regional/art films
- **Fix:** Normal, shows rich diversity

---

# Shared - All Pages

## 15. Movies with Rating

### **Business Purpose**
Counts movies that have an IMDb rating (not null/blank). Used for data quality analysis and understanding dataset completeness.

### **DAX Formula**
```dax
Movies with Rating = 
CALCULATE(
    [Total Movies],
    NOT(ISBLANK(FCT_MOVIES[imdb_rating]))
)
```

### **How It Works**

**Function Breakdown:**
- `CALCULATE()` - Applies filter
- `[Total Movies]` - Base measure
- `NOT(ISBLANK(...))` - Filter condition

**Breaking down the filter:**
- `ISBLANK(FCT_MOVIES[imdb_rating])` - Returns TRUE if rating is blank
- `NOT(...)` - Reverses it, returns TRUE if rating is NOT blank
- Result: Only counts movies with ratings

**What happens:**
1. Looks at all movies in current context
2. Checks if imdb_rating is not blank
3. Counts only movies with ratings
4. Returns count

### **Expected Value**
- **Full dataset:** ~40,000-45,000 (most movies have ratings)
- **Should be close to Total Movies** (high data quality)
- **Difference:** Movies without IMDb ratings

### **Where to Use**
- Data quality dashboards
- Coverage analysis
- Optional: Page 1 for transparency

### **Format**
- Type: Whole number
- Separator: Comma
- Example: `43,256`

### **Business Insights**

**Data Quality Metric:**
```
Coverage % = Movies with Rating / Total Movies
```
- **>95%:** Excellent coverage
- **90-95%:** Good coverage
- **<90%:** Data quality concern

**Why movies lack ratings?**
- Very new releases (not rated yet)
- Very old films (not on IMDb)
- Regional films (not submitted to IMDb)
- Unreleased or limited releases

### **Common Issues**

**Issue:** Equals Total Movies exactly
- **Cause:** All movies have ratings
- **Fix:** Perfect! Great data quality

**Issue:** Much lower than Total Movies
- **Cause:** Many movies without ratings
- **Fix:** Investigate data source, consider filtering

---

## Summary Table: All 15 Measures

| # | Measure | Page | Purpose | Expected Value |
|---|---------|------|---------|----------------|
| 1 | Total Movies | 1 | Count all movies | ~46,000 |
| 2 | Avg Rating | 1 | Average quality | ~6.2 |
| 3 | Total Languages | 1 | Linguistic diversity | 19 |
| 4 | Excellent Movies | 1 | High-quality count | ~2,225 |
| 5 | Total Votes | 2 | Engagement level | ~75M |
| 6 | Avg Duration | 2 | Typical runtime | ~134 min |
| 7 | Silent Era Movies | 3 | 1913-1939 count | ~127 |
| 8 | Golden Age Movies | 3 | 1940-1969 count | ~1,456 |
| 9 | Modern Era Movies | 3 | 1970-1999 count | ~10,234 |
| 10 | Contemporary Movies | 3 | 2000-2024 count | ~32,876 |
| 11 | Decade Growth % | 3 | Growth rate | -40% to +100% |
| 12 | Blockbusters | 4 | Popular + quality | ~687 |
| 13 | Quality Score | 4 | Composite metric | ~33 |
| 14 | Hidden Gems | 4 | Underrated films | ~287 |
| 15 | Movies with Rating | All | Data quality | ~43,256 |

---

## DAX Patterns Used

### **Pattern 1: Simple Aggregation**
```dax
Measure = FUNCTION(Table[Column])
```
Examples: Total Movies, Avg Rating, Total Votes, Avg Duration

### **Pattern 2: Filtered Aggregation**
```dax
Measure = 
CALCULATE(
    [Base Measure],
    Filter Condition
)
```
Examples: Excellent Movies, Era Movies, Blockbusters, Hidden Gems

### **Pattern 3: Multi-Condition Filter**
```dax
Measure = 
CALCULATE(
    [Base Measure],
    Condition1,
    Condition2
)
```
Examples: Blockbusters (popularity AND rating)

### **Pattern 4: Variable-Based Calculation**
```dax
Measure = 
VAR Variable1 = Calculation1
VAR Variable2 = Calculation2
RETURN Formula
```
Examples: Decade Growth %, Quality Score

### **Pattern 5: Distinct Count**
```dax
Measure = DISTINCTCOUNT(Table[Column])
```
Examples: Total Languages

---

## Best Practices Applied

✅ **Reusability:** Base measures used in complex measures  
✅ **Readability:** Variables for complex calculations  
✅ **Safety:** DIVIDE() to handle division by zero  
✅ **Context-awareness:** All measures respect filters  
✅ **Performance:** Efficient calculations, no unnecessary iterations  
✅ **Formatting:** Appropriate number formats for each measure  
✅ **Organization:** Grouped by dashboard page  

---

## Testing Your Measures

### **Quick Validation Queries**

**Test all core measures:**
```dax
EVALUATE
ROW(
    "Total Movies", [Total Movies],
    "Avg Rating", [Avg Rating],
    "Total Languages", [Total Languages],
    "Excellent Movies", [Excellent Movies]
)
```

**Test era measures:**
```dax
EVALUATE
ROW(
    "Silent Era", [Silent Era Movies],
    "Golden Age", [Golden Age Movies],
    "Modern Era", [Modern Era Movies],
    "Contemporary", [Contemporary Movies]
)
```

**Test quality measures:**
```dax
EVALUATE
ROW(
    "Blockbusters", [Blockbusters],
    "Quality Score", [Quality Score],
    "Hidden Gems", [Hidden Gems]
)
```

---

## Next Steps

Now that you understand all your measures:

1. ✅ **Verify** - Check each measure shows expected values
2. ✅ **Test** - Apply filters and see measures respond correctly
3. ✅ **Build** - Start creating visuals using these measures
4. ✅ **Analyze** - Use measures to gain business insights

**Ready to build your dashboard!** 🎬📊✨
