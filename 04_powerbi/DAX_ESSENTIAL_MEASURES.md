# 🎬 BoxOffice CARTEL - Essential DAX Measures

## Quick Setup: Only What You Need

This guide contains **only the 15 essential measures** required for the complete dashboard. No extras, no fluff.

---

## Step 1: Create Measures Table

1. Open Power BI Desktop
2. Go to **Modeling** tab → **New Table**
3. Enter:

```dax
_Measures = {1}
```

4. Press **Enter**

---

## Step 2: Create All Essential Measures

Copy and paste each measure below into Power BI:
- Click on `_Measures` table
- Modeling tab → **New Measure**
- Paste the DAX code
- Press **Enter**

---

## Essential Measures (15 Total)

### **1. Total Movies**
```dax
Total Movies = COUNTROWS(FCT_MOVIES)
```
**Format:** Whole number, thousands separator  
**Used in:** All pages

---

### **2. Avg Rating**
```dax
Avg Rating = AVERAGE(FCT_MOVIES[imdb_rating])
```
**Format:** Number, 1 decimal place  
**Used in:** Pages 1, 2, 3

---

### **3. Total Votes**
```dax
Total Votes = SUM(FCT_MOVIES[vote_count])
```
**Format:** Whole number, thousands separator  
**Used in:** Pages 2, 4

---

### **4. Total Languages**
```dax
Total Languages = DISTINCTCOUNT(DIM_LANGUAGE[language_name])
```
**Format:** Whole number  
**Used in:** Page 1 KPI card

---

### **5. Excellent Movies**
```dax
Excellent Movies = 
CALCULATE(
    [Total Movies],
    DIM_RATING[rating_category] = "Excellent"
)
```
**Format:** Whole number, thousands separator  
**Used in:** Pages 1, 4

---

### **6. Silent Era Movies**
```dax
Silent Era Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Silent Era"
)
```
**Format:** Whole number, thousands separator  
**Used in:** Page 3 era card

---

### **7. Golden Age Movies**
```dax
Golden Age Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Golden Age"
)
```
**Format:** Whole number, thousands separator  
**Used in:** Page 3 era card

---

### **8. Modern Era Movies**
```dax
Modern Era Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Modern Era"
)
```
**Format:** Whole number, thousands separator  
**Used in:** Page 3 era card

---

### **9. Contemporary Movies**
```dax
Contemporary Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Contemporary"
)
```
**Format:** Whole number, thousands separator  
**Used in:** Page 3 era card

---

### **10. Decade Growth %**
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
**Format:** Percentage, 0 decimal places  
**Used in:** Page 3 growth indicator

---

### **11. Blockbusters**
```dax
Blockbusters = 
CALCULATE(
    [Total Movies],
    DIM_POPULARITY[popularity_tier] = "Very High",
    DIM_RATING[rating_category] IN {"Excellent", "Good"}
)
```
**Format:** Whole number, thousands separator  
**Used in:** Page 4 blockbuster card

---

### **12. Quality Score**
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
**Format:** Whole number  
**Used in:** Page 4 quality gauge

---

### **13. Hidden Gems**
```dax
Hidden Gems = 
CALCULATE(
    [Total Movies],
    FCT_MOVIES[imdb_rating] >= 8.0,
    FCT_MOVIES[vote_count] < 1000
)
```
**Format:** Whole number  
**Used in:** Page 4 hidden gems table filter

---

### **14. Avg Duration**
```dax
Avg Duration = AVERAGE(FCT_MOVIES[duration_minutes])
```
**Format:** Whole number + " min" custom format  
**Used in:** Page 2 KPI cards

---

### **15. Movies with Rating**
```dax
Movies with Rating = 
CALCULATE(
    [Total Movies],
    NOT(ISBLANK(FCT_MOVIES[imdb_rating]))
)
```
**Format:** Whole number, thousands separator  
**Used in:** Data quality analysis (optional)

---

## Step 3: Format Each Measure

For each measure, select it and format:

### **Whole Numbers (Most measures):**
1. Select measure
2. Measure tools → Format: **Whole number**
3. Check **Use 1000 separator (,)**

### **Decimals (Avg Rating):**
1. Select measure
2. Format: **Decimal number**
3. Decimal places: **1**

### **Percentages (Decade Growth %):**
1. Select measure
2. Format: **Percentage**
3. Decimal places: **0**

### **Custom Format (Avg Duration):**
1. Select measure
2. Format: **Whole number**
3. In visual, add " min" as suffix

---

## Step 4: Organize (Optional but Recommended)

Select each measure and set Display Folder:

| Measure | Display Folder |
|---------|----------------|
| Total Movies, Avg Rating, Total Votes, Total Languages, Avg Duration | `Core Metrics` |
| Excellent Movies, Quality Score | `Quality` |
| Silent Era, Golden Age, Modern Era, Contemporary, Decade Growth % | `Time Intelligence` |
| Blockbusters, Hidden Gems | `Discovery` |
| Movies with Rating | `Data Quality` |

---

## Quick Copy: All 15 Measures

```dax
// 1. Total Movies
Total Movies = COUNTROWS(FCT_MOVIES)

// 2. Avg Rating
Avg Rating = AVERAGE(FCT_MOVIES[imdb_rating])

// 3. Total Votes
Total Votes = SUM(FCT_MOVIES[vote_count])

// 4. Total Languages
Total Languages = DISTINCTCOUNT(DIM_LANGUAGE[language_name])

// 5. Excellent Movies
Excellent Movies = 
CALCULATE(
    [Total Movies],
    DIM_RATING[rating_category] = "Excellent"
)

// 6. Silent Era Movies
Silent Era Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Silent Era"
)

// 7. Golden Age Movies
Golden Age Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Golden Age"
)

// 8. Modern Era Movies
Modern Era Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Modern Era"
)

// 9. Contemporary Movies
Contemporary Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Contemporary"
)

// 10. Decade Growth %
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

// 11. Blockbusters
Blockbusters = 
CALCULATE(
    [Total Movies],
    DIM_POPULARITY[popularity_tier] = "Very High",
    DIM_RATING[rating_category] IN {"Excellent", "Good"}
)

// 12. Quality Score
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

// 13. Hidden Gems
Hidden Gems = 
CALCULATE(
    [Total Movies],
    FCT_MOVIES[imdb_rating] >= 8.0,
    FCT_MOVIES[vote_count] < 1000
)

// 14. Avg Duration
Avg Duration = AVERAGE(FCT_MOVIES[duration_minutes])

// 15. Movies with Rating
Movies with Rating = 
CALCULATE(
    [Total Movies],
    NOT(ISBLANK(FCT_MOVIES[imdb_rating]))
)
```

---

## Measure Usage by Page

### **Page 1: Executive Overview**
- Total Movies
- Avg Rating
- Total Languages
- Excellent Movies

### **Page 2: Regional Industries**
- Total Movies
- Avg Rating
- Total Votes
- Avg Duration
- Excellent Movies

### **Page 3: Time Intelligence**
- Total Movies
- Avg Rating
- Silent Era Movies
- Golden Age Movies
- Modern Era Movies
- Contemporary Movies
- Decade Growth %

### **Page 4: Quality & Discovery**
- Total Movies
- Avg Rating
- Total Votes
- Excellent Movies
- Blockbusters
- Quality Score
- Hidden Gems

---

## Validation Checklist

After creating all measures, verify:

- [ ] All 15 measures created
- [ ] No errors in any measure
- [ ] Formatting applied correctly
- [ ] Display folders set (optional)
- [ ] Test each measure in a card visual

---

## Quick Test

Create a simple table visual with:
- DIM_LANGUAGE[language_name]
- Total Movies
- Avg Rating
- Excellent Movies

**Expected results:**
- Hindi should have highest Total Movies (~15,000)
- Avg Rating should be around 6.5-6.8
- Excellent Movies should be subset of Total Movies

---

## Next Steps

✅ Measures created  
✅ Measures formatted  
✅ Measures tested  
→ **Start building visuals!**

Refer to:
- **[COMPLETE_DASHBOARD_BUILD_GUIDE.md](file:///D:/forge/boxoffice-cartel/04_powerbi/COMPLETE_DASHBOARD_BUILD_GUIDE.md)** for visual creation
- **[DASHBOARD_LAYOUTS_REFERENCE.md](file:///D:/forge/boxoffice-cartel/04_powerbi/DASHBOARD_LAYOUTS_REFERENCE.md)** for layout reference

---

**That's it! Just 15 measures for the complete dashboard.** 🚀📊
