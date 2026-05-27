# 🎬 BoxOffice CARTEL - Complete Power BI Integration Guide

## 📋 Table of Contents
1. [Prerequisites](#prerequisites)
2. [Connect Power BI to Snowflake](#connect-power-bi-to-snowflake)
3. [Import Star Schema Tables](#import-star-schema-tables)
4. [Configure Relationships](#configure-relationships)
5. [Create DAX Measures](#create-dax-measures)
6. [Build Dashboard Pages](#build-dashboard-pages)
7. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### ✅ What You Need:
- [x] Power BI Desktop installed
- [x] Snowflake account credentials
- [x] Gold layer deployed (~43,000 movies)
- [x] Star schema validated (6 tables)

### 📊 Your Data:
- **Database:** BOXOFFICE_CARTEL
- **Schema:** SILVER_gold
- **Tables:** 6 (5 dimensions + 1 fact)
- **Rows:** ~43,000 movies

---

## 1. Connect Power BI to Snowflake

### **Step 1.1: Open Power BI Desktop**
1. Launch Power BI Desktop
2. Click **Get Data** (or Home → Get Data)
3. Search for "Snowflake"
4. Select **Snowflake** connector
5. Click **Connect**

### **Step 1.2: Enter Connection Details**

**Server:**
```
<your-account-locator>.snowflakecomputing.com
```
Example: `abc12345.us-east-1.snowflakecomputing.com`

**Warehouse:**
```
CARTEL_WH
```

**Advanced Options (Optional):**
- Database: `BOXOFFICE_CARTEL`
- Role: `ACCOUNTADMIN` (or your role)

Click **OK**

### **Step 1.3: Authenticate**

**Username:** Your Snowflake username  
**Password:** Your Snowflake password

Click **Connect**

---

## 2. Import Star Schema Tables

### **Step 2.1: Navigate to Schema**

In the Navigator window:
1. Expand **BOXOFFICE_CARTEL** database
2. Expand **SILVER_gold** schema
3. You should see 6 tables

### **Step 2.2: Select All Tables**

Check the boxes for:
- ✅ `DIM_LANGUAGE` (19 rows)
- ✅ `DIM_GENRE` (~100 rows)
- ✅ `DIM_TIME` (112 rows)
- ✅ `DIM_RATING` (5 rows)
- ✅ `DIM_POPULARITY` (5 rows)
- ✅ `FCT_MOVIES` (~43,000 rows)

### **Step 2.3: Load Data**

**Option A: Import (Recommended)**
- Click **Load** to import data into Power BI
- Faster performance for this dataset size
- Data refreshes on demand

**Option B: DirectQuery**
- Click **Transform Data** → Advanced Editor
- Change connection mode to DirectQuery
- Real-time data, slower performance

**Choose Import** for best experience.

---

## 3. Configure Relationships

### **Step 3.1: Open Model View**

Click **Model** icon on the left sidebar (looks like three connected boxes)

### **Step 3.2: Verify Auto-Detected Relationships**

Power BI should auto-detect these relationships:

| From (Fact) | To (Dimension) | Cardinality |
|-------------|----------------|-------------|
| FCT_MOVIES[language_key] | DIM_LANGUAGE[language_key] | Many-to-One (*:1) |
| FCT_MOVIES[genre_key] | DIM_GENRE[genre_key] | Many-to-One (*:1) |
| FCT_MOVIES[time_key] | DIM_TIME[time_key] | Many-to-One (*:1) |
| FCT_MOVIES[rating_key] | DIM_RATING[rating_key] | Many-to-One (*:1) |
| FCT_MOVIES[popularity_key] | DIM_POPULARITY[popularity_key] | Many-to-One (*:1) |

### **Step 3.3: Create Missing Relationships (If Needed)**

If any relationship is missing:
1. Click **Manage Relationships**
2. Click **New**
3. Select tables and columns
4. Set **Cardinality:** Many-to-One (*:1)
5. Set **Cross filter direction:** Single
6. Click **OK**

### **Step 3.4: Verify Star Schema**

Your model should look like:
```
DIM_LANGUAGE ──┐
DIM_GENRE ─────┤
DIM_TIME ──────┼──→ FCT_MOVIES
DIM_RATING ────┤
DIM_POPULARITY ┘
```

---

## 4. Create DAX Measures

### **Step 4.1: Create Measures Table**

1. Go to **Data** view
2. Right-click in the **Fields** pane
3. Select **New Table**
4. Enter: `_Measures = {1}`
5. Press Enter

### **Step 4.2: Add Core Measures**

Click on `_Measures` table, then create these measures:

#### **Total Movies**
```dax
Total Movies = COUNTROWS(FCT_MOVIES)
```

#### **Average Rating**
```dax
Avg Rating = AVERAGE(FCT_MOVIES[imdb_rating])
```

#### **Total Votes**
```dax
Total Votes = SUM(FCT_MOVIES[vote_count])
```

#### **Avg Duration**
```dax
Avg Duration = AVERAGE(FCT_MOVIES[duration_minutes])
```

#### **Movies with Rating**
```dax
Movies with Rating = 
CALCULATE(
    COUNTROWS(FCT_MOVIES),
    FCT_MOVIES[has_rating] = TRUE
)
```

#### **Rating Percentage**
```dax
Rating % = 
DIVIDE(
    [Movies with Rating],
    [Total Movies],
    0
)
```

#### **Excellent Movies**
```dax
Excellent Movies = 
CALCULATE(
    COUNTROWS(FCT_MOVIES),
    DIM_RATING[rating_category] = "Excellent"
)
```

#### **Blockbusters**
```dax
Blockbusters = 
CALCULATE(
    COUNTROWS(FCT_MOVIES),
    DIM_POPULARITY[popularity_tier] = "Very High"
)
```

---

## 5. Build Dashboard Pages

### **Page 1: Overview Dashboard**

#### **5.1.1: Add KPI Cards**

Create 4 cards at the top:

**Card 1: Total Movies**
- Visual: Card
- Field: `[Total Movies]`
- Format: 43K

**Card 2: Average Rating**
- Visual: Card
- Field: `[Avg Rating]`
- Format: 6.5

**Card 3: Languages**
- Visual: Card
- Field: `DIM_LANGUAGE[language_name]` (Count Distinct)
- Format: 19

**Card 4: Excellent Movies**
- Visual: Card
- Field: `[Excellent Movies]`
- Format: 5.2K

#### **5.1.2: Add Charts**

**Chart 1: Movies by Language (Bar Chart)**
- Visual: Clustered Bar Chart
- Y-axis: `DIM_LANGUAGE[language_name]`
- X-axis: `[Total Movies]`
- Sort: Descending by Total Movies

**Chart 2: Movies by Decade (Line Chart)**
- Visual: Line Chart
- X-axis: `DIM_TIME[decade]`
- Y-axis: `[Total Movies]`
- Legend: `DIM_TIME[era]`

**Chart 3: Rating Distribution (Donut Chart)**
- Visual: Donut Chart
- Legend: `DIM_RATING[rating_category]`
- Values: `[Total Movies]`
- Colors: Green (Excellent), Blue (Good), Yellow (Average), Red (Poor)

**Chart 4: Top Genres (Treemap)**
- Visual: Treemap
- Group: `DIM_GENRE[primary_genre]`
- Values: `[Total Movies]`

---

### **Page 2: Language Analysis**

#### **5.2.1: Add Slicers**

**Slicer 1: Language Category**
- Visual: Slicer (Dropdown)
- Field: `DIM_LANGUAGE[language_category]`

**Slicer 2: Era**
- Visual: Slicer (Dropdown)
- Field: `DIM_TIME[era]`

#### **5.2.2: Add Visuals**

**Table: Language Performance**
- Visual: Table
- Columns:
  - `DIM_LANGUAGE[language_name]`
  - `DIM_LANGUAGE[regional_industry]`
  - `[Total Movies]`
  - `[Avg Rating]`
  - `[Total Votes]`

**Chart: Regional Industry Comparison**
- Visual: Clustered Column Chart
- X-axis: `DIM_LANGUAGE[regional_industry]`
- Y-axis: `[Total Movies]`, `[Avg Rating]` (dual axis)

---

### **Page 3: Time Trends**

**Chart 1: Movies Over Time**
- Visual: Area Chart
- X-axis: `DIM_TIME[year]`
- Y-axis: `[Total Movies]`
- Legend: `DIM_TIME[era]`

**Chart 2: Rating Trends by Era**
- Visual: Line Chart
- X-axis: `DIM_TIME[era]`
- Y-axis: `[Avg Rating]`

**Chart 3: Decade Heatmap**
- Visual: Matrix
- Rows: `DIM_TIME[decade]`
- Columns: `DIM_RATING[rating_category]`
- Values: `[Total Movies]`
- Conditional Formatting: Color scale

---

### **Page 4: Quality & Popularity**

**Chart 1: Rating vs Popularity**
- Visual: Scatter Chart
- X-axis: `FCT_MOVIES[vote_count]`
- Y-axis: `FCT_MOVIES[imdb_rating]`
- Legend: `DIM_LANGUAGE[language_name]`
- Size: `[Total Movies]`

**Chart 2: Popularity Distribution**
- Visual: Stacked Bar Chart
- Y-axis: `DIM_POPULARITY[popularity_tier]`
- X-axis: `[Total Movies]`
- Legend: `DIM_RATING[rating_category]`

**Table: Top 20 Movies**
- Visual: Table
- Columns:
  - `FCT_MOVIES[movie_name]`
  - `DIM_LANGUAGE[language_name]`
  - `FCT_MOVIES[release_year]`
  - `FCT_MOVIES[imdb_rating]`
  - `FCT_MOVIES[vote_count]`
- Filter: Top 20 by `[Total Votes]`

---

## 6. Advanced Features

### **6.1: Add Bookmarks**

Create bookmarks for different views:
1. View → Bookmarks Pane
2. Set up view (filters, selections)
3. Click **Add** bookmark
4. Name it (e.g., "Bollywood Focus")

### **6.2: Add Drill-Through**

Enable drill-through from overview to details:
1. Create detail page
2. Add drill-through field (e.g., `DIM_LANGUAGE[language_name]`)
3. Right-click on visual → Drill through

### **6.3: Add Tooltips**

Create custom tooltips:
1. Create new page
2. Set page type to "Tooltip"
3. Add small visuals
4. Assign to main visuals

---

## 7. Troubleshooting

### **Issue: Can't Connect to Snowflake**

**Solution:**
- Verify account locator format
- Check warehouse is running
- Confirm credentials
- Try without database/role in advanced options

### **Issue: Tables Not Showing**

**Solution:**
```sql
-- Run in Snowflake to verify
SHOW TABLES IN SCHEMA SILVER_gold;
```
- Ensure you're looking in `SILVER_gold` schema
- Check user has SELECT permissions

### **Issue: Relationships Not Auto-Detected**

**Solution:**
- Manually create relationships (see Step 3.3)
- Verify key columns exist in both tables
- Check data types match

### **Issue: Slow Performance**

**Solution:**
- Use Import mode instead of DirectQuery
- Reduce visual complexity
- Filter data at source
- Aggregate in DAX measures

### **Issue: Measures Not Working**

**Solution:**
- Check measure syntax
- Verify table/column names
- Use CALCULATE for filtered measures
- Test with simple COUNT first

---

## 📊 Sample Dashboard Layout

```
┌─────────────────────────────────────────────────────┐
│  BoxOffice CARTEL - Indian Cinema Analytics        │
├──────────┬──────────┬──────────┬──────────┬─────────┤
│ 43,000   │  6.5     │   19     │  5,200   │         │
│ Movies   │ Avg Rate │Languages │Excellent │         │
├──────────┴──────────┴──────────┴──────────┴─────────┤
│                                                      │
│  Movies by Language        Movies by Decade         │
│  ████████████ Hindi        ─────────────────        │
│  ████████ Tamil                    /\               │
│  ██████ Telugu                    /  \              │
│                                  /    \             │
├──────────────────────────────────────────────────────┤
│  Rating Distribution       Top Genres               │
│     ●●●●● Excellent        ████ Drama               │
│     ●●●● Good              ███ Action               │
│     ●● Average             ██ Comedy                │
└──────────────────────────────────────────────────────┘
```

---

## ✅ Checklist

- [ ] Power BI Desktop installed
- [ ] Connected to Snowflake
- [ ] Imported all 6 tables
- [ ] Verified 5 relationships
- [ ] Created measures table
- [ ] Added 8+ core measures
- [ ] Built Overview page
- [ ] Built Language Analysis page
- [ ] Built Time Trends page
- [ ] Built Quality & Popularity page
- [ ] Saved .pbix file

---

## 🎯 Next Steps

1. **Publish to Power BI Service** (if you have Pro license)
2. **Schedule Data Refresh** (daily/weekly)
3. **Share with Stakeholders**
4. **Create Mobile Layout**
5. **Add Row-Level Security** (if needed)

---

**Your complete data pipeline is ready!** 🚀🎬

Bronze (Raw) → Silver (Cleaned) → Gold (Star Schema) → Power BI (Insights)
