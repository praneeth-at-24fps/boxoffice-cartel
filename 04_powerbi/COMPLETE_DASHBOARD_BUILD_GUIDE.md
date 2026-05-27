# 🎬 BoxOffice CARTEL - Complete Dashboard Build Guide

## 📋 Table of Contents
1. [Dashboard Overview](#dashboard-overview)
2. [Page 1: Executive Overview](#page-1-executive-overview)
3. [Page 2: Regional Industries](#page-2-regional-industries)
4. [Page 3: Time Intelligence](#page-3-time-intelligence)
5. [Page 4: Quality & Discovery](#page-4-quality--discovery)
6. [Design & Formatting](#design--formatting)
7. [Final Touches](#final-touches)

---

## Dashboard Overview

### **Structure:**
- **4 Pages** - Each telling a different story
- **Canvas Size:** 1920 x 1080 (16:9 ratio)
- **Theme:** Cinema Dark (Black background, Gold accents)
- **Total Build Time:** ~2-3 hours

### **Color Palette:**
```
Background: #0a0a0a (Theater Black)
Primary: #FFD700 (Gold)
Secondary: #DC143C (Cinema Red)
Accent: #4169E1 (Royal Blue)
Text: #FFFFFF (White)
Subtle: #808080 (Gray)
```

---

# Page 1: Executive Overview

## 🎯 Purpose
High-level snapshot of Indian cinema with key metrics and trends.

---

## 📐 Page Layout (1920 x 1080)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  BoxOffice CARTEL                                                               │
│  Indian Cinema Analytics Dashboard                                             │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌────────┐ ┌────────┐│
│  │  43,000  │  │   6.5    │  │    19    │  │  5,200   │  │  Era   │ │ Region ││
│  │  Movies  │  │ Avg Rate │  │Languages │  │Excellent │  │ Filter │ │ Filter ││
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  └────────┘ └────────┘│
│                                                                                 │
│  ┌─────────────────────────┐  ┌─────────────────────────┐  ┌────────┐         │
│  │                         │  │   Cinema Growth         │  │ Rating │         │
│  │  Regional Industry      │  │   Timeline              │  │ Distri-│         │
│  │  Treemap                │  │   (1913-2024)           │  │ bution │         │
│  │                         │  │                         │  │        │         │
│  │  ████ Bollywood         │  │      ╱╲                 │  │ ●●● Ex │         │
│  │  ███ Tollywood          │  │     ╱  ╲                │  │ ●● Gd  │         │
│  │  ██ Kollywood           │  │    ╱    ╲               │  │ ● Avg  │         │
│  │                         │  │   ╱      ╲              │  │        │         │
│  └─────────────────────────┘  └─────────────────────────┘  └────────┘         │
│                                                                                 │
│  ┌────────────────────────────────────────────────────────────────────────┐   │
│  │ Top 10 Languages                                                        │   │
│  │ ████████████████ Hindi                                                  │   │
│  │ ██████████ Tamil                                                        │   │
│  │ ████████ Telugu                                                         │   │
│  └────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  📊 Key Insights: Hindi dominates | Telugu & Tamil growing | Avg: 6.5/10      │
└─────────────────────────────────────────────────────────────────────────────────┘
```

**Visual Count:** 7 visuals + 2 slicers  
**Grid:** 4 KPI cards (top) + 3 main visuals (middle) + 1 bar chart + insights

---

## Step 1.1: Create Page & Setup

### **1.1.1: Add New Page**
1. Click **+ icon** at bottom (or right-click page tabs → New Page)
2. Rename page: **"1. Executive Overview"**
3. Right-click page → **Page Information**
   - Name: `1. Executive Overview`
   - Description: `High-level metrics and trends`

### **1.1.2: Set Canvas Background**
1. Click on blank canvas area
2. Format pane → **Canvas background**
   - Color: `#0a0a0a` (black)
   - Transparency: 0%
3. Format pane → **Page information**
   - Canvas settings → Size: **16:9**

---

## Step 1.2: Add Page Header

### **1.2.1: Create Title Text Box**
1. Insert → **Text box**
2. Position: X=40, Y=20, Width=800, Height=60
3. Text: `BoxOffice CARTEL`
4. Format:
   - Font: **Segoe UI Bold**
   - Size: **36pt**
   - Color: **#FFD700** (Gold)
   - Alignment: Left

### **1.2.2: Create Subtitle**
1. Insert → **Text box**
2. Position: X=40, Y=75, Width=800, Height=30
3. Text: `Indian Cinema Analytics Dashboard`
4. Format:
   - Font: **Segoe UI**
   - Size: **16pt**
   - Color: **#FFFFFF** (White)
   - Alignment: Left

### **1.2.3: Add Decorative Line**
1. Insert → **Shapes** → **Line**
2. Position: X=40, Y=115, Width=1840, Height=2
3. Format:
   - Color: **#FFD700** (Gold)
   - Transparency: 50%

---

## Step 1.3: Create KPI Cards (Top Row)

### **Card 1: Total Movies**

**1.3.1: Insert Card Visual**
1. Visualizations → **Card**
2. Position: X=40, Y=140, Width=280, Height=140

**1.3.2: Add Measure**
- Fields: `[Total Movies]`

**1.3.3: Format Card**
- **Callout value:**
  - Font: Segoe UI Bold
  - Size: 48pt
  - Color: #FFD700
- **Category label:**
  - Text: "Total Movies"
  - Font: Segoe UI
  - Size: 14pt
  - Color: #FFFFFF
- **Background:**
  - Color: #1a1a1a
  - Transparency: 0%
  - Border: On, Color #FFD700, Width 2px
- **Effects:**
  - Shadow: On, Color #000000, Transparency 50%

---

### **Card 2: Average Rating**

**1.3.4: Insert Card Visual**
1. Visualizations → **Card**
2. Position: X=340, Y=140, Width=280, Height=140

**1.3.5: Add Measure**
- Fields: `[Avg Rating]`

**1.3.6: Format Card**
- **Callout value:**
  - Font: Segoe UI Bold
  - Size: 48pt
  - Color: #4169E1 (Blue)
  - Display units: None
  - Decimal places: 1
- **Category label:**
  - Text: "Average Rating"
  - Font: Segoe UI
  - Size: 14pt
  - Color: #FFFFFF
- **Background:** Same as Card 1
- **Effects:** Same as Card 1

---

### **Card 3: Total Languages**

**1.3.7: Insert Card Visual**
1. Visualizations → **Card**
2. Position: X=640, Y=140, Width=280, Height=140

**1.3.8: Add Measure**
- Create new measure:
```dax
Total Languages = DISTINCTCOUNT(DIM_LANGUAGE[language_name])
```
- Fields: `[Total Languages]`

**1.3.9: Format Card**
- **Callout value:**
  - Font: Segoe UI Bold
  - Size: 48pt
  - Color: #DC143C (Red)
- **Category label:**
  - Text: "Languages"
- **Background & Effects:** Same as previous cards

---

### **Card 4: Excellent Movies**

**1.3.10: Insert Card Visual**
1. Visualizations → **Card**
2. Position: X=940, Y=140, Width=280, Height=140

**1.3.11: Add Measure**
- Fields: `[Excellent Movies]`

**1.3.12: Format Card**
- **Callout value:**
  - Font: Segoe UI Bold
  - Size: 48pt
  - Color: #32CD32 (Green)
- **Category label:**
  - Text: "Excellent Movies"
- **Background & Effects:** Same as previous cards

---

## Step 1.4: Add Slicers (Filter Panel)

### **Slicer 1: Era Filter**

**1.4.1: Insert Slicer**
1. Visualizations → **Slicer**
2. Position: X=1240, Y=140, Width=320, Height=140

**1.4.2: Add Field**
- Fields: `DIM_TIME[era]`

**1.4.3: Format Slicer**
- **Slicer settings:**
  - Style: Dropdown
  - Show "Select all": On
- **Slicer header:**
  - Text: "Era"
  - Font: Segoe UI Bold, 14pt
  - Color: #FFD700
- **Background:**
  - Color: #1a1a1a
  - Border: On, Color #FFD700

---

### **Slicer 2: Language Category**

**1.4.4: Insert Slicer**
1. Visualizations → **Slicer**
2. Position: X=1580, Y=140, Width=300, Height=140

**1.4.5: Add Field**
- Fields: `DIM_LANGUAGE[language_category]`

**1.4.6: Format Slicer**
- Same formatting as Era slicer
- Header text: "Region"

---

## Step 1.5: Main Visuals

### **Visual 1: Regional Industry Treemap**

**1.5.1: Insert Treemap**
1. Visualizations → **Treemap**
2. Position: X=40, Y=300, Width=580, Height=400

**1.5.2: Add Fields**
- **Group:** `DIM_LANGUAGE[regional_industry]`
- **Values:** `[Total Movies]`
- **Tooltips:** `[Avg Rating]`, `[Total Votes]`

**1.5.3: Format Treemap**
- **Title:**
  - Text: "Movies by Regional Industry"
  - Font: Segoe UI Bold, 16pt
  - Color: #FFFFFF
- **Data labels:**
  - Font: Segoe UI Bold, 12pt
  - Color: #FFFFFF
- **Data colors:**
  - Use gradient based on Total Movies
  - Start: #4169E1
  - End: #FFD700
- **Background:**
  - Color: #1a1a1a
  - Border: On, Color #808080

---

### **Visual 2: Timeline Area Chart**

**1.5.4: Insert Area Chart**
1. Visualizations → **Area chart**
2. Position: X=640, Y=300, Width=580, Height=400

**1.5.5: Add Fields**
- **X-axis:** `DIM_TIME[year]`
- **Y-axis:** `[Total Movies]`
- **Legend:** `DIM_TIME[era]`

**1.5.6: Format Area Chart**
- **Title:**
  - Text: "Cinema Growth Timeline (1913-2024)"
  - Font: Segoe UI Bold, 16pt
- **X-axis:**
  - Title: "Year"
  - Font: 10pt
  - Color: #FFFFFF
- **Y-axis:**
  - Title: "Number of Movies"
  - Font: 10pt
- **Legend:**
  - Position: Top
  - Font: 10pt
- **Data colors:**
  - Silent Era: #808080 (Gray)
  - Golden Age: #FFD700 (Gold)
  - Modern Era: #4169E1 (Blue)
  - Contemporary: #DC143C (Red)
- **Background:** Same as Treemap

---

### **Visual 3: Rating Distribution Donut**

**1.5.7: Insert Donut Chart**
1. Visualizations → **Donut chart**
2. Position: X=1240, Y=300, Width=320, Height=400

**1.5.8: Add Fields**
- **Legend:** `DIM_RATING[rating_category]`
- **Values:** `[Total Movies]`

**1.5.9: Format Donut Chart**
- **Title:**
  - Text: "Quality Distribution"
  - Font: Segoe UI Bold, 16pt
- **Detail labels:**
  - Label contents: Category, Percentage
  - Font: 11pt
- **Data colors:**
  - Excellent: #32CD32 (Green)
  - Good: #4169E1 (Blue)
  - Average: #FFD700 (Gold)
  - Poor: #DC143C (Red)
  - Not Rated: #808080 (Gray)
- **Legend:**
  - Position: Bottom
  - Font: 10pt

---

### **Visual 4: Top Languages Bar Chart**

**1.5.10: Insert Clustered Bar Chart**
1. Visualizations → **Clustered bar chart**
2. Position: X=1580, Y=300, Width=300, Height=400

**1.5.11: Add Fields**
- **Y-axis:** `DIM_LANGUAGE[language_name]`
- **X-axis:** `[Total Movies]`
- **Tooltips:** `[Avg Rating]`

**1.5.12: Format Bar Chart**
- **Title:**
  - Text: "Top 10 Languages"
  - Font: Segoe UI Bold, 16pt
- **Y-axis:**
  - Sort by: Total Movies (Descending)
  - Top N filter: 10
- **Data labels:**
  - On
  - Position: Inside end
  - Font: 10pt
- **Data colors:**
  - Single color: #FFD700

---

## Step 1.6: Add Insights Text Box

**1.6.1: Create Insights Box**
1. Insert → **Text box**
2. Position: X=40, Y=720, Width=1840, Height=80
3. Text:
```
📊 Key Insights: Hindi cinema (Bollywood) dominates with 15,000+ movies | 
Telugu (Tollywood) and Tamil (Kollywood) are growing rapidly | 
Contemporary era (2000+) shows highest production volume | 
Average rating across all languages: 6.5/10
```
4. Format:
   - Font: Segoe UI
   - Size: 12pt
   - Color: #FFFFFF
   - Background: #1a1a1a
   - Border: On, Color #FFD700

---

## Step 1.7: Test Interactivity

**1.7.1: Test Slicers**
1. Select "Contemporary" in Era slicer
2. Verify all visuals update
3. Clear selection

**1.7.2: Test Cross-Filtering**
1. Click on "Bollywood" in treemap
2. Verify other visuals filter
3. Click again to clear

**1.7.3: Save**
- File → Save
- Name: `BoxOffice_CARTEL_Dashboard.pbix`

---

# Page 2: Regional Industries

## 🎯 Purpose
Deep dive into language-specific performance and regional industry comparison.

---

## 📐 Page Layout (1920 x 1080)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  BoxOffice CARTEL                                                               │
│  Regional Industry Deep Dive                                                    │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌────┐ ┌────┐ ┌────┐ ┌────┐  ┌────────┐ │
│  │  Language    │  │   Decade     │  │43K │ │6.5 │ │5.2K│ │134 │  │Compare │ │
│  │  Selector    │  │   Filter     │  │Mov │ │Rate│ │Exc │ │min │  │Buttons │ │
│  │  ☐ Hindi     │  │ [1990][2000] │  └────┘ └────┘ └────┘ └────┘  └────────┘ │
│  │  ☐ Tamil     │  │ [2010][2020] │                                            │
│  │  ☐ Telugu    │  │              │                                            │
│  └──────────────┘  └──────────────┘                                            │
│                                                                                 │
│  ┌──────────────────────────────────────┐  ┌──────────────────────────────┐   │
│  │  Language Performance Matrix         │  │  Regional Industry           │   │
│  │  ┌────────┬──────┬──────┬──────┐    │  │  Comparison                  │   │
│  │  │Language│Movies│Rating│Votes │    │  │                              │   │
│  │  ├────────┼──────┼──────┼──────┤    │  │  ████ Bollywood              │   │
│  │  │Hindi   │15000 │ 6.8  │500K  │    │  │  ███ Tollywood               │   │
│  │  │Tamil   │12000 │ 6.5  │400K  │    │  │  ██ Kollywood                │   │
│  │  │Telugu  │10000 │ 6.4  │350K  │    │  │  █ Others                    │   │
│  │  └────────┴──────┴──────┴──────┘    │  │                              │   │
│  └──────────────────────────────────────┘  └──────────────────────────────┘   │
│                                                                                 │
│  ┌────────────────────────────────────────────────────────────────────────┐   │
│  │  Genre Distribution by Language (100% Stacked)                         │   │
│  │  Hindi    ████████████████████████████████████████                     │   │
│  │  Tamil    ████████████████████████████████████████                     │   │
│  │  Telugu   ████████████████████████████████████████                     │   │
│  │           Drama  Action  Comedy  Romance  Thriller                     │   │
│  └────────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────┘
```

**Visual Count:** 6 visuals + 2 slicers + 3 bookmark buttons  
**Grid:** Filters (top) + KPI cards + Matrix (left) + Charts (right)

---

## Step 2.1: Create Page

**2.1.1: Add New Page**
1. Click **+** icon
2. Rename: **"2. Regional Industries"**
3. Set canvas background: #0a0a0a

**2.1.2: Add Header**
1. Copy header from Page 1 (Ctrl+C, Ctrl+V)
2. Update subtitle: `Regional Industry Deep Dive`

---

## Step 2.2: Add Filter Panel

### **Slicer 1: Language Selector**

**2.2.1: Insert Slicer**
1. Visualizations → **Slicer**
2. Position: X=40, Y=140, Width=400, Height=200

**2.2.2: Add Field**
- Fields: `DIM_LANGUAGE[language_name]`

**2.2.3: Format Slicer**
- **Style:** List (vertical)
- **Selection:** Multi-select with Ctrl
- **Header:** "Select Languages"
- **Background:** #1a1a1a
- **Border:** #FFD700

---

### **Slicer 2: Decade Filter**

**2.2.4: Insert Slicer**
1. Visualizations → **Slicer**
2. Position: X=460, Y=140, Width=400, Height=200

**2.2.5: Add Field**
- Fields: `DIM_TIME[decade]`

**2.2.6: Format Slicer**
- **Style:** Tile
- **Orientation:** Horizontal wrap
- **Header:** "Decade"
- Same background/border as Language slicer

---

## Step 2.3: Main Visuals

### **Visual 1: Language Performance Matrix**

**2.3.1: Insert Matrix**
1. Visualizations → **Matrix**
2. Position: X=40, Y=360, Width=820, Height=440

**2.3.2: Add Fields**
- **Rows:** `DIM_LANGUAGE[language_name]`, `DIM_LANGUAGE[regional_industry]`
- **Values:** 
  - `[Total Movies]`
  - `[Avg Rating]`
  - `[Total Votes]`
  - `[Excellent Movies]`

**2.3.3: Format Matrix**
- **Title:** "Language Performance Metrics"
- **Row headers:**
  - Font: Segoe UI Bold, 11pt
  - Background: #1a1a1a
- **Values:**
  - Font: Segoe UI, 10pt
  - Alignment: Right
- **Conditional formatting:**
  - Total Movies: Data bars (Blue)
  - Avg Rating: Background color (Green gradient)
  - Total Votes: Data bars (Gold)
- **Grid:**
  - Vertical grid: On
  - Horizontal grid: On
  - Color: #808080

---

### **Visual 2: Regional Industry Comparison**

**2.3.4: Insert Clustered Column Chart**
1. Visualizations → **Clustered column chart**
2. Position: X=880, Y=360, Width=500, Height=440

**2.3.5: Add Fields**
- **X-axis:** `DIM_LANGUAGE[regional_industry]`
- **Y-axis:** `[Total Movies]`
- **Legend:** `DIM_RATING[rating_category]`

**2.3.6: Format Column Chart**
- **Title:** "Movies by Industry & Quality"
- **X-axis:**
  - Rotate labels: 45°
  - Font: 10pt
- **Y-axis:**
  - Title: "Number of Movies"
- **Legend:**
  - Position: Right
- **Data colors:** Same as Page 1 rating colors

---

### **Visual 3: Genre Preferences by Language**

**2.3.7: Insert Stacked Bar Chart**
1. Visualizations → **100% Stacked bar chart**
2. Position: X=1400, Y=360, Width=480, Height=440

**2.3.8: Add Fields**
- **Y-axis:** `DIM_LANGUAGE[language_name]`
- **X-axis:** `[Total Movies]`
- **Legend:** `DIM_GENRE[genre_category]`

**2.3.9: Format Stacked Bar**
- **Title:** "Genre Distribution by Language"
- **Y-axis:**
  - Top N: 10 languages
  - Sort: By Total Movies
- **Data labels:**
  - Show percentage
  - Font: 9pt
- **Legend:**
  - Position: Bottom

---

## Step 2.4: Add KPI Cards

### **Cards for Selected Language(s)**

**2.4.1: Create 4 Small Cards**
Positions: X=880, Y=140, Width=200, Height=100 each
Spacing: 20px between cards

**Card 1:** `[Total Movies]` - Selected languages
**Card 2:** `[Avg Rating]` - Selected languages
**Card 3:** `[Excellent Movies]` - Selected languages
**Card 4:** Create measure:
```dax
Avg Duration (Selected) = AVERAGE(FCT_MOVIES[duration_minutes])
```

Format all cards with same style as Page 1.

---

## Step 2.5: Add Comparison Feature

**2.5.1: Create Bookmark for Bollywood**
1. Select "Hindi" in language slicer
2. View → Bookmarks → Add
3. Name: "Bollywood Focus"

**2.5.2: Create Bookmark for Tollywood**
1. Select "Telugu" in language slicer
2. Add bookmark
3. Name: "Tollywood Focus"

**2.5.3: Create Bookmark for Kollywood**
1. Select "Tamil"
2. Add bookmark
3. Name: "Kollywood Focus"

**2.5.4: Add Bookmark Navigator Buttons**
1. Insert → Buttons → Blank
2. Create 3 buttons at X=1400, Y=140
3. Assign bookmarks to each button
4. Format buttons:
   - Text: "Bollywood", "Tollywood", "Kollywood"
   - Background: #1a1a1a
   - Border: #FFD700

---

# Page 3: Time Intelligence

## 🎯 Purpose
Analyze cinema evolution across decades and eras.

---

## 📐 Page Layout (1920 x 1080)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  BoxOffice CARTEL                                                               │
│  Cinema Evolution Timeline                                                      │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────┐     │
│  │  Timeline Slicer: [1913 ═══════════════════════════════════ 2024]    │     │
│  └───────────────────────────────────────────────────────────────────────┘     │
│                                                                                 │
│  ┌────────────────────────────────────────────────────┐  ┌──────────────┐     │
│  │  Production Volume & Quality Trends                │  │  Silent Era  │     │
│  │                                                     │  │    1,234     │     │
│  │      ████                                           │  ├──────────────┤     │
│  │     ████░                                           │  │  Golden Age  │     │
│  │    ████░░                                           │  │    5,678     │     │
│  │   ████░░░  ─── Rating                              │  ├──────────────┤     │
│  │  ████░░░░                                           │  │  Modern Era  │     │
│  │ ████░░░░░                                           │  │   15,234     │     │
│  │████░░░░░░                                           │  ├──────────────┤     │
│  │1913    1950    1980    2000    2024                │  │Contemporary  │     │
│  │                                                     │  │   20,854     │     │
│  └────────────────────────────────────────────────────┘  └──────────────┘     │
│                                                                                 │
│  ┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────┐    │
│  │  Decade Heatmap      │  │  Era Statistics      │  │  Growth Rate     │    │
│  │  ┌────┬────┬────┐   │  │  ┌────┬──────┬────┐ │  │                  │    │
│  │  │1920│░░░░│    │   │  │  │Era │Movies│Rate│ │  │      +45%        │    │
│  │  │1950│░░░░│░░░░│   │  │  │Sil │ 1234 │7.2 │ │  │   Decade Growth  │    │
│  │  │1980│████│████│   │  │  │Gld │ 5678 │6.8 │ │  │                  │    │
│  │  │2010│████│████│   │  │  │Mod │15234 │6.5 │ │  │  Recent: 2020-24 │    │
│  │  └────┴────┴────┘   │  │  └────┴──────┴────┘ │  │  ████████        │    │
│  └──────────────────────┘  └──────────────────────┘  └──────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────────┘
```

**Visual Count:** 8 visuals + 1 timeline slicer  
**Grid:** Timeline (top) + Large combo chart (left) + Era cards (right) + Bottom row analytics

---

## Step 3.1: Create Page

**3.1.1: Add New Page**
1. Click **+**
2. Rename: **"3. Time Intelligence"**
3. Set canvas background: #0a0a0a
4. Add header (copy from Page 1)
5. Update subtitle: `Cinema Evolution Timeline`

---

## Step 3.2: Add Timeline Slicer

**3.2.1: Insert Timeline Slicer**
1. Visualizations → **Slicer**
2. Position: X=40, Y=140, Width=1840, Height=100

**3.2.2: Add Field**
- Fields: `DIM_TIME[year]`

**3.2.3: Format Timeline**
- **Style:** Between (range selector)
- **Header:** "Select Time Period"
- **Font:** Segoe UI Bold, 14pt
- **Background:** #1a1a1a
- **Border:** #FFD700

---

## Step 3.3: Main Visuals

### **Visual 1: Movies Over Time (Large)**

**3.3.1: Insert Line and Stacked Column Chart**
1. Visualizations → **Line and stacked column chart**
2. Position: X=40, Y=260, Width=1200, Height=440

**3.3.2: Add Fields**
- **Shared axis:** `DIM_TIME[year]`
- **Column values:** `[Total Movies]`
- **Line values:** `[Avg Rating]`
- **Legend:** `DIM_TIME[era]`

**3.3.3: Format Chart**
- **Title:** "Production Volume & Quality Trends"
- **X-axis:**
  - Title: "Year"
  - Font: 10pt
- **Y-axis (Column):**
  - Title: "Movies Produced"
  - Color: #4169E1
- **Y-axis (Line):**
  - Title: "Average Rating"
  - Color: #FFD700
- **Data colors:**
  - Columns: By era (same as Page 1)
  - Line: #FFD700 (Gold)
- **Markers:**
  - Show markers: On
  - Size: 4

---

### **Visual 2: Era Comparison Cards**

**3.3.4: Create 4 Era Cards**
Position: X=1260, Y=260, Width=300, Height=100 each
Spacing: 10px vertical

**Card 1: Silent Era (1913-1939)**
- Measure:
```dax
Silent Era Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Silent Era"
)
```
- Background: #808080

**Card 2: Golden Age (1940-1969)**
- Measure:
```dax
Golden Age Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Golden Age"
)
```
- Background: #FFD700

**Card 3: Modern Era (1970-1999)**
- Measure:
```dax
Modern Era Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Modern Era"
)
```
- Background: #4169E1

**Card 4: Contemporary (2000+)**
- Measure:
```dax
Contemporary Movies = 
CALCULATE(
    [Total Movies],
    DIM_TIME[era] = "Contemporary"
)
```
- Background: #DC143C

---

### **Visual 3: Decade Heatmap**

**3.3.5: Insert Matrix**
1. Visualizations → **Matrix**
2. Position: X=40, Y=720, Width=600, Height=300

**3.3.6: Add Fields**
- **Rows:** `DIM_TIME[decade]`
- **Columns:** `DIM_RATING[rating_category]`
- **Values:** `[Total Movies]`

**3.3.7: Format Matrix**
- **Title:** "Quality Distribution by Decade"
- **Conditional formatting:**
  - Background color
  - Gradient: White → Gold → Red
  - Based on: Total Movies
- **Values:**
  - Font: 10pt
  - Alignment: Center

---

### **Visual 4: Era Statistics Table**

**3.3.8: Insert Table**
1. Visualizations → **Table**
2. Position: X=660, Y=720, Width=580, Height=300

**3.3.9: Add Fields**
- Columns:
  - `DIM_TIME[era]`
  - `[Total Movies]`
  - `[Avg Rating]`
  - `[Excellent Movies]`
  - Create measure:
```dax
Avg Duration by Era = AVERAGE(FCT_MOVIES[duration_minutes])
```

**3.3.10: Format Table**
- **Title:** "Era Performance Summary"
- **Style:** Alternating rows
- **Header:**
  - Background: #FFD700
  - Font: Segoe UI Bold, 11pt
- **Values:**
  - Font: 10pt
  - Number format: Whole number for counts, 1 decimal for rating

---

### **Visual 5: Growth Rate Indicator**

**3.3.11: Insert Card**
1. Position: X=1260, Y=720, Width=300, Height=140

**3.3.12: Create Growth Measure**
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

**3.3.13: Format Card**
- **Callout value:**
  - Font: 36pt
  - Color: #32CD32 (if positive)
  - Format: Percentage, 1 decimal
- **Category label:** "Decade Growth"

---

### **Visual 6: Recent Trends (Last 5 Years)**

**3.3.14: Insert Clustered Column Chart**
1. Position: X=1260, Y=880, Width=300, Height=140

**3.3.15: Add Fields**
- **X-axis:** `DIM_TIME[year]`
- **Y-axis:** `[Total Movies]`
- **Filter:** Year >= 2020

**3.3.16: Format**
- **Title:** "Recent Production (2020-2024)"
- **Data labels:** On
- **Data color:** #DC143C

---

# Page 4: Quality & Discovery

## 🎯 Purpose
Explore quality metrics, discover top movies, and analyze popularity patterns.

---

## 📐 Page Layout (1920 x 1080)

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│  BoxOffice CARTEL                                                               │
│  Excellence & Blockbuster Analysis                                              │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌──────────────┐  ┌──────────────────┐  ┌──────────────────┐                 │
│  │ Search Movie │  │ Rating Category  │  │ Popularity Tier  │                 │
│  │ [________]   │  │ [Ex][Gd][Av][Pr] │  │ [VH][Hi][Md][Lo] │                 │
│  └──────────────┘  └──────────────────┘  └──────────────────┘                 │
│                                                                                 │
│  ┌──────────────────────────────────────┐  ┌────────────────────────────────┐ │
│  │  Rating vs Popularity Scatter        │  │  Top 20 Movies                 │ │
│  │                                      │  │  ┌──────┬────┬────┬────┬────┐ │ │
│  │  10│        ●                        │  │  │Movie │Lang│Year│Rate│Vote│ │ │
│  │   9│      ● ●  ●                     │  │  ├──────┼────┼────┼────┼────┤ │ │
│  │   8│    ●  ● ●  ●                    │  │  │Movie1│Hin │2020│9.2 │50K │ │ │
│  │   7│  ●  ●  ●  ●  ●                  │  │  │Movie2│Tam │2019│9.0 │45K │ │ │
│  │   6│ ●  ●  ●  ●  ●  ●                │  │  │Movie3│Tel │2021│8.9 │40K │ │ │
│  │   5│●  ●  ●  ●  ●  ●  ●              │  │  └──────┴────┴────┴────┴────┘ │ │
│  │    └─────────────────────            │  │                                │ │
│  │     100  1K  10K 100K  1M            │  │  [Conditional Formatting]      │ │
│  └──────────────────────────────────────┘  └────────────────────────────────┘ │
│                                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Quality Mix  │  │ Blockbusters │  │ Excellence   │  │ Popularity   │      │
│  │ by Language  │  │              │  │ by Genre     │  │ Breakdown    │      │
│  │ ████████     │  │    2,345     │  │ Drama ████   │  │ ●●● VH       │      │
│  │ ░░░░████     │  │  High Q+Pop  │  │ Action ███   │  │ ●● Hi        │      │
│  │ ░░░░░███     │  │              │  │ Comedy ██    │  │ ● Med        │      │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                                                 │
│  ┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────┐    │
│  │  Hidden Gems         │  │  Quality Score       │  │  (Reserved)      │    │
│  │  Movie1 | Hindi | 9.2│  │  ┌────────────┐     │  │                  │    │
│  │  Movie2 | Tamil | 9.0│  │  │     72     │     │  │                  │    │
│  │  Movie3 | Telugu| 8.9│  │  └────────────┘     │  │                  │    │
│  └──────────────────────┘  └──────────────────────┘  └──────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────────┘
```

**Visual Count:** 8 visuals + 3 slicers  
**Grid:** Search/Filters (top) + Scatter + Table (middle) + 4 cards + 3 bottom visuals

---

## Step 4.1: Create Page

**4.1.1: Add New Page**
1. Click **+**
2. Rename: **"4. Quality & Discovery"**
3. Set canvas background: #0a0a0a
4. Add header
5. Update subtitle: `Excellence & Blockbuster Analysis`

---

## Step 4.2: Add Search & Filters

### **Search Box**

**4.2.1: Insert Slicer**
1. Position: X=40, Y=140, Width=400, Height=80

**4.2.2: Add Field**
- Fields: `FCT_MOVIES[movie_name]`

**4.2.3: Format**
- **Style:** Dropdown with search
- **Header:** "Search Movies"
- **Background:** #1a1a1a

---

### **Quality Filters**

**4.2.4: Rating Category Slicer**
1. Position: X=460, Y=140, Width=400, Height=80
2. Field: `DIM_RATING[rating_category]`
3. Style: Tile (horizontal)

**4.2.5: Popularity Tier Slicer**
1. Position: X=880, Y=140, Width=400, Height=80
2. Field: `DIM_POPULARITY[popularity_tier]`
3. Style: Tile (horizontal)

---

## Step 4.3: Main Visuals

### **Visual 1: Rating vs Popularity Scatter**

**4.3.1: Insert Scatter Chart**
1. Position: X=40, Y=240, Width=820, Height=480

**4.3.2: Add Fields**
- **X-axis:** `FCT_MOVIES[vote_count]`
- **Y-axis:** `FCT_MOVIES[imdb_rating]`
- **Legend:** `DIM_LANGUAGE[language_name]`
- **Size:** `FCT_MOVIES[duration_minutes]`
- **Details:** `FCT_MOVIES[movie_name]`

**4.3.3: Format Scatter**
- **Title:** "Rating vs Popularity Analysis"
- **X-axis:**
  - Title: "Vote Count (Popularity)"
  - Scale: Logarithmic
- **Y-axis:**
  - Title: "IMDb Rating"
  - Range: 0-10
- **Markers:**
  - Size range: 5-20
  - Transparency: 70%
- **Legend:**
  - Position: Right
  - Top N: 10 languages

---

### **Visual 2: Top 20 Movies Table**

**4.3.4: Insert Table**
1. Position: X=880, Y=240, Width=600, Height=480

**4.3.5: Add Fields**
- Columns:
  - `FCT_MOVIES[movie_name]`
  - `DIM_LANGUAGE[language_name]`
  - `DIM_GENRE[primary_genre]`
  - `FCT_MOVIES[release_year]`
  - `FCT_MOVIES[imdb_rating]`
  - `FCT_MOVIES[vote_count]`

**4.3.6: Format Table**
- **Title:** "Top 20 Movies by Rating"
- **Filter:** Top 20 by IMDb Rating
- **Style:**
  - Alternating rows
  - Row height: 30px
- **Conditional formatting:**
  - Rating column: Data bars (Green)
  - Vote count column: Data bars (Gold)
- **Tooltips:** Add genre, duration

---

### **Visual 3: Quality Distribution by Language**

**4.3.7: Insert 100% Stacked Column Chart**
1. Position: X=1500, Y=240, Width=380, Height=240

**4.3.8: Add Fields**
- **X-axis:** `DIM_LANGUAGE[language_name]`
- **Y-axis:** `[Total Movies]`
- **Legend:** `DIM_RATING[rating_category]`

**4.3.9: Format**
- **Title:** "Quality Mix by Language"
- **X-axis:**
  - Top N: 10
  - Rotate labels: 45°
- **Data labels:**
  - Show percentage
  - Font: 9pt
- **Data colors:** Rating category colors

---

### **Visual 4: Blockbuster Spotlight**

**4.3.10: Insert Card**
1. Position: X=1500, Y=500, Width=380, Height=100

**4.3.11: Add Measure**
```dax
Blockbuster Count = 
CALCULATE(
    [Total Movies],
    DIM_POPULARITY[popularity_tier] = "Very High",
    DIM_RATING[rating_category] IN {"Excellent", "Good"}
)
```

**4.3.12: Format**
- **Callout value:**
  - Font: 42pt
  - Color: #FFD700
- **Category label:** "Blockbusters (High Quality + High Popularity)"

---

### **Visual 5: Excellence by Genre**

**4.3.13: Insert Clustered Bar Chart**
1. Position: X=40, Y=740, Width=600, Height=280

**4.3.14: Add Fields**
- **Y-axis:** `DIM_GENRE[primary_genre]`
- **X-axis:** `[Excellent Movies]`

**4.3.15: Format**
- **Title:** "Excellent Movies by Genre"
- **Y-axis:**
  - Top N: 15
  - Sort: Descending
- **Data labels:** On
- **Data color:** #32CD32

---

### **Visual 6: Popularity Breakdown**

**4.3.16: Insert Donut Chart**
1. Position: X=660, Y=740, Width=400, Height=280

**4.3.17: Add Fields**
- **Legend:** `DIM_POPULARITY[popularity_tier]`
- **Values:** `[Total Movies]`
- **Tooltips:** `[Avg Rating]`

**4.3.18: Format**
- **Title:** "Popularity Distribution"
- **Detail labels:**
  - Category + Percentage
  - Font: 11pt
- **Data colors:**
  - Very High: #DC143C
  - High: #FFD700
  - Medium: #4169E1
  - Low: #808080
  - No Data: #404040

---

### **Visual 7: Hidden Gems**

**4.3.19: Insert Table**
1. Position: X=1080, Y=740, Width=400, Height=280

**4.3.20: Create Hidden Gems Measure**
```dax
Is Hidden Gem = 
    FCT_MOVIES[imdb_rating] >= 8.0 &&
    FCT_MOVIES[vote_count] < 1000
```

**4.3.21: Add Fields**
- Columns:
  - `FCT_MOVIES[movie_name]`
  - `DIM_LANGUAGE[language_name]`
  - `FCT_MOVIES[release_year]`
  - `FCT_MOVIES[imdb_rating]`
- **Filter:** Is Hidden Gem = TRUE
- **Top N:** 10 by rating

**4.3.22: Format**
- **Title:** "Hidden Gems (High Rating, Low Votes)"
- **Style:** Minimal
- **Font:** 9pt

---

### **Visual 8: Quality Trend Indicator**

**4.3.23: Insert Gauge**
1. Position: X=1500, Y=620, Width=380, Height=100

**4.3.24: Create Measure**
```dax
Quality Score = 
VAR ExcellentPct = DIVIDE([Excellent Movies], [Total Movies], 0)
VAR GoodPct = DIVIDE(
    CALCULATE([Total Movies], DIM_RATING[rating_category] = "Good"),
    [Total Movies],
    0
)
RETURN (ExcellentPct * 100) + (GoodPct * 50)
```

**4.3.25: Format Gauge**
- **Title:** "Overall Quality Score"
- **Min:** 0
- **Max:** 100
- **Target:** 50
- **Colors:**
  - 0-30: Red
  - 30-60: Yellow
  - 60-100: Green

---

# Design & Formatting

## Global Theme Settings

### **Step DF.1: Create Custom Theme**

**DF.1.1: Create Theme JSON**
Save as `BoxOffice_Theme.json`:

```json
{
  "name": "BoxOffice CARTEL",
  "dataColors": [
    "#FFD700",
    "#DC143C",
    "#4169E1",
    "#32CD32",
    "#FF8C00",
    "#9370DB",
    "#20B2AA",
    "#FF69B4"
  ],
  "background": "#0a0a0a",
  "foreground": "#FFFFFF",
  "tableAccent": "#FFD700",
  "good": "#32CD32",
  "neutral": "#FFD700",
  "bad": "#DC143C",
  "visualStyles": {
    "*": {
      "*": {
        "background": [{
          "color": {"solid": {"color": "#1a1a1a"}},
          "transparency": 0
        }],
        "border": [{
          "color": {"solid": {"color": "#808080"}},
          "show": true
        }],
        "title": [{
          "fontColor": {"solid": {"color": "#FFFFFF"}},
          "fontFamily": "Segoe UI",
          "fontSize": 14
        }]
      }
    }
  }
}
```

**DF.1.2: Import Theme**
1. View → Themes → Browse for themes
2. Select `BoxOffice_Theme.json`
3. Apply to all pages

---

### **Step DF.2: Sync Slicers Across Pages**

**DF.2.1: Sync Era Slicer**
1. Select Era slicer on Page 1
2. View → Sync slicers
3. Check all pages
4. Set "Visible" for Page 1 only

**DF.2.2: Sync Language Category**
1. Select Language Category slicer
2. Sync to all pages
3. Visible on Page 1 only

---

### **Step DF.3: Add Page Navigation**

**DF.3.1: Create Navigation Buttons**
On each page, add 4 buttons at top-right:

Position: X=1400, Y=20, Width=120, Height=40 each
Spacing: 10px horizontal

**Button 1:** "Overview" → Page 1
**Button 2:** "Regional" → Page 2
**Button 3:** "Timeline" → Page 3
**Button 4:** "Quality" → Page 4

**DF.3.2: Format Navigation Buttons**
- **Fill:**
  - Default: #1a1a1a
  - On hover: #FFD700
- **Text:**
  - Default: #FFFFFF
  - On hover: #0a0a0a
  - Font: Segoe UI Bold, 11pt
- **Border:**
  - Color: #FFD700
  - Width: 2px
- **Action:**
  - Type: Page navigation
  - Destination: Respective page

---

### **Step DF.4: Add Tooltips**

**DF.4.1: Create Tooltip Page**
1. Add new page: "Tooltip - Movie Details"
2. Set page type: Tooltip
3. Canvas size: 320 x 240

**DF.4.2: Add Tooltip Content**
- Movie name (Title)
- Language
- Genre
- Year
- Rating
- Votes
- Duration

**DF.4.3: Assign Tooltip**
1. Select scatter chart on Page 4
2. Format → Tooltips
3. Type: Report page
4. Page: "Tooltip - Movie Details"

---

# Final Touches

## Step FT.1: Add Branding

**FT.1.1: Add Logo**
1. Insert → Image
2. Position: X=1820, Y=20 (top-right corner)
3. Size: 60x60
4. Image: Your logo or cinema icon

**FT.1.2: Add Footer**
On each page:
1. Insert → Text box
2. Position: X=40, Y=1040, Width=1840, Height=30
3. Text: `Data Source: IMDb | Movies: 43,000 | Languages: 19 | Years: 1913-2024 | Last Updated: [Date]`
4. Format:
   - Font: Segoe UI, 9pt
   - Color: #808080
   - Alignment: Center

---

## Step FT.2: Performance Optimization

**FT.2.1: Reduce Visual Interactions**
For each visual:
1. Format → Edit interactions
2. Disable unnecessary cross-filtering
3. Keep only meaningful interactions

**FT.2.2: Optimize Measures**
Review all measures for:
- Use of variables
- Efficient filtering
- Avoiding nested CALCULATE

**FT.2.3: Set Default Filters**
1. Page 1: No default filters
2. Page 2: No default filters
3. Page 3: Last 10 years
4. Page 4: Excellent + Good ratings

---

## Step FT.3: Testing Checklist

**FT.3.1: Functionality Tests**
- [ ] All slicers work correctly
- [ ] Cross-filtering behaves as expected
- [ ] Bookmarks navigate properly
- [ ] Tooltips display correctly
- [ ] Drill-through works (if added)

**FT.3.2: Visual Tests**
- [ ] All titles are visible
- [ ] Data labels don't overlap
- [ ] Colors are consistent
- [ ] Legends are readable
- [ ] No truncated text

**FT.3.3: Data Tests**
- [ ] Numbers match source data
- [ ] Calculations are correct
- [ ] Filters apply properly
- [ ] No blank visuals

**FT.3.4: Performance Tests**
- [ ] Page load time < 3 seconds
- [ ] Slicer response < 1 second
- [ ] No lag when filtering
- [ ] Smooth scrolling

---

## Step FT.4: Documentation

**FT.4.1: Create User Guide**
Document:
- How to use slicers
- What each page shows
- Key insights to look for
- Bookmark navigation

**FT.4.2: Add Help Button**
1. Insert → Button → Help
2. Position: X=1760, Y=20
3. Action: Open URL or show text box with instructions

---

## Step FT.5: Publish & Share

**FT.5.1: Save Final Version**
1. File → Save As
2. Name: `BoxOffice_CARTEL_Dashboard_v1.0.pbix`

**FT.5.2: Publish to Power BI Service** (Optional)
1. Home → Publish
2. Select workspace
3. Configure refresh schedule

**FT.5.3: Export PDF** (Optional)
1. File → Export → PDF
2. Select all pages
3. Save for sharing

---

## ✅ Completion Checklist

### **Pages Complete:**
- [ ] Page 1: Executive Overview (7 visuals)
- [ ] Page 2: Regional Industries (6 visuals)
- [ ] Page 3: Time Intelligence (8 visuals)
- [ ] Page 4: Quality & Discovery (8 visuals)

### **Features Complete:**
- [ ] Custom theme applied
- [ ] Slicers synced
- [ ] Navigation buttons added
- [ ] Tooltips configured
- [ ] Branding added
- [ ] Footer on all pages

### **Quality Checks:**
- [ ] All visuals formatted
- [ ] Colors consistent
- [ ] Text readable
- [ ] Performance optimized
- [ ] Tested on different screen sizes

---

## 🎯 Total Build Summary

**Pages:** 4  
**Visuals:** 29  
**Measures:** 15+  
**Slicers:** 8  
**Bookmarks:** 3  
**Estimated Build Time:** 2-3 hours  

---

**Your complete BoxOffice CARTEL dashboard is ready!** 🎬✨

Start with Page 1 and work through each step. Take your time with formatting - it makes a huge difference in the final product!
