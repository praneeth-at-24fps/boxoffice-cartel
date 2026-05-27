# 🌏 Page 2: Regional Industries - Step-by-Step Build Guide

## Complete Instructions for Building Page 2

This guide will walk you through creating Page 2 of your BoxOffice CARTEL dashboard, focusing on regional language performance and industry analysis.

---

## 📋 What You'll Build

**Page 2: Regional Industries**
- 1 Matrix Visual (Language Performance Grid)
- 1 Clustered Column Chart (Regional Comparison)
- 1 Stacked Bar Chart (Genre Distribution by Language)
- 1 Line Chart (Vote Trends by Language)
- 2 KPI Cards (Total Votes, Avg Duration)
- 2 Slicers (Era, Region) - Synced from Page 1
- 1 Text Box (Regional Insights)

**Time to complete:** 35-45 minutes

---

## 📐 Visual Layout Reference

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│ (40, 20)                                                                                │
│ Regional Industries Analysis                                    1920 x 1080 px          │
├─────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                         │
│ (40, 100)                                    (1240, 100)         (1580, 100)           │
│ ┌──────────────────────────────────────┐    ┌─────────────┐    ┌─────────────┐        │
│ │  Language Performance Matrix         │    │ 24,427,509  │    │    124      │        │
│ │  ┌────────┬──────┬──────┬──────┐    │    │ Total Votes │    │ Avg Duration│        │
│ │  │Language│Movies│Rating│Votes │    │    │             │    │             │        │
│ │  ├────────┼──────┼──────┼──────┤    │    │  320x120    │    │  300x120    │        │
│ │  │Hindi   │15.2K │ 6.3  │12.5M │    │    └─────────────┘    └─────────────┘        │
│ │  │Tamil   │ 8.5K │ 6.5  │ 5.2M │    │                                               │
│ │  │Telugu  │ 7.8K │ 6.4  │ 4.8M │    │                                               │
│ │  │...     │ ...  │ ...  │ ...  │    │                                               │
│ │  └────────┴──────┴──────┴──────┘    │                                               │
│ │                                      │                                               │
│ │  1180 x 420                          │                                               │
│ └──────────────────────────────────────┘                                               │
│                                                                                         │
│ (40, 540)                              (660, 540)                                      │
│ ┌────────────────────────────────┐    ┌──────────────────────────────────────┐        │
│ │ Regional Comparison            │    │ Genre Distribution by Language       │        │
│ │                                │    │                                      │        │
│ │  ████ North  ████ South        │    │ Hindi    ████████ Drama ████ Action │        │
│ │  ████ East   ████ West         │    │ Tamil    ██████ Romance ████ Comedy │        │
│ │                                │    │ Telugu   ████████ Action ████ Drama │        │
│ │  600 x 280                     │    │                                      │        │
│ │  Clustered Column              │    │  1220 x 280                          │        │
│ └────────────────────────────────┘    │  Stacked Bar                         │        │
│                                        └──────────────────────────────────────┘        │
│                                                                                         │
│ (40, 840)                                                                              │
│ ┌───────────────────────────────────────────────────────────────────────────────────┐ │
│ │ Vote Trends by Language (Line Chart)                                              │ │
│ │                                                                                    │ │
│ │  1840 x 180                                                                        │ │
│ └───────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                         │
│ (40, 1040)                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────────────────┐ │
│ │ 🌏 Regional Insights: North India (Hindi) dominates production | South shows...   │ │
│ │ 1840 x 40                                                                          │ │
│ └───────────────────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

### **Position Summary Table:**

| Visual | X | Y | Width | Height | Color Theme |
|--------|---|---|-------|--------|-------------|
| **Header** | 40 | 20 | 800 | 60 | Gold/White |
| **Matrix** | 40 | 100 | 1180 | 420 | Gold border |
| **KPI 1: Total Votes** | 1240 | 100 | 320 | 120 | Gold border |
| **KPI 2: Avg Duration** | 1580 | 100 | 300 | 120 | Gold border |
| **Regional Comparison** | 40 | 540 | 600 | 280 | Blue border |
| **Genre Distribution** | 660 | 540 | 1220 | 280 | Red border |
| **Vote Trends** | 40 | 840 | 1840 | 180 | Green border |
| **Insights Text** | 40 | 1040 | 1840 | 40 | Gray border |

---

## Step 1: Create New Page

### **1.1 Add New Page**
1. Click the **➕ (plus icon)** at the bottom
2. A new page appears

### **1.2 Rename Page**
1. **Right-click** on the new page tab
2. Select **"Rename Page"**
3. Type: `2. Regional Industries`
4. Press **Enter**

✅ **Checkpoint:** You should see "2. Regional Industries" at the bottom

---

## Step 2: Set Canvas & Header

### **2.1 Configure Canvas**
1. **View** tab → **Page view** → **Fit to page**
2. **Format** tab → **Canvas settings**
   - **Type:** Custom
   - **Width:** 1920 px
   - **Height:** 1080 px
3. **Canvas background**
   - **Color:** `#0a0a0a` (black)
   - **Transparency:** 0%

### **2.2 Add Header**
1. **Insert** tab → **Text box**
2. Type: `Regional Industries Analysis`
3. Format:
   - **Font:** Segoe UI Bold
   - **Size:** 28 pt
   - **Color:** `#FFD700` (gold)
   - **Alignment:** Left
4. Position:
   - **X:** 40 px
   - **Y:** 20 px
   - **Width:** 800 px
   - **Height:** 60 px

✅ **Checkpoint:** Gold header at top

---

## Step 3: Create Language Performance Matrix

### **3.1 Insert Matrix Visual**
1. Click blank area
2. In **Visualizations**, click **Matrix** icon

### **3.2 Add Fields**
1. **Rows:** Drag `DIM_LANGUAGE[language_name]`
2. **Values:** 
   - Drag `_Measures[Total Movies]`
   - Drag `_Measures[Avg Rating]`
   - Drag `_Measures[Total Votes]`

### **3.3 Format Matrix - Style**
1. **Format visual** → **Visual** → **Style presets**
2. Select **"Bold header"** or **"Minimal"**

### **3.4 Format Matrix - Grid**
1. **Visual** → **Grid**
2. **Vertical grid:** ON
   - **Color:** `#333333` (dark gray)
   - **Width:** 1 px
3. **Horizontal grid:** ON
   - **Color:** `#333333`
   - **Width:** 1 px

### **3.5 Format Matrix - Column Headers**
1. **Visual** → **Column headers**
2. **Font color:** `#FFD700` (gold)
3. **Background color:** `#1a1a1a` (dark gray)
4. **Font:** Segoe UI Bold
5. **Text size:** 12 pt
6. **Alignment:** Center

### **3.6 Format Matrix - Row Headers**
1. **Visual** → **Row headers**
2. **Font color:** `#FFFFFF` (white)
3. **Background color:** `#1a1a1a`
4. **Font:** Segoe UI
5. **Text size:** 11 pt

### **3.7 Format Matrix - Values**
1. **Visual** → **Values**
2. **Font color:** `#FFFFFF` (white)
3. **Background color:** `#0a0a0a` (black)
4. **Text size:** 11 pt
5. **Alignment:** Right

### **3.8 Format Matrix - Conditional Formatting**
1. Click on **Total Movies** in Values
2. Click **fx** (conditional formatting)
3. **Format style:** Gradient
4. **Based on:** Total Movies
5. **Minimum:** `#4A4A4A` (dark gray)
6. **Maximum:** `#FFD700` (gold)
7. Click **OK**

### **3.9 Format Matrix - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#FFD700`, 2px

### **3.10 Format Matrix - Title**
1. **General** → **Title**
2. **Title text:** "Language Performance Matrix"
3. **Font color:** `#FFD700`
4. **Font:** Segoe UI Bold
5. **Text size:** 16 pt

### **3.11 Position Matrix**
1. **X:** 40 px
2. **Y:** 100 px
3. **Width:** 1180 px
4. **Height:** 420 px

✅ **Checkpoint:** Matrix showing languages with movies, ratings, and votes

---

## Step 4: Create KPI Card 1 - Total Votes

### **4.1 Insert Card**
1. Click blank area
2. Add **Card** visual

### **4.2 Add Measure**
1. Drag `_Measures[Total Votes]` to the card

### **4.3 Format Card**
1. **Callout value:**
   - **Color:** `#FFD700` (gold)
   - **Font:** Segoe UI Bold
   - **Text size:** 36 pt
   - **Display units:** Auto
   - **Value decimal places:** 0
2. **Category label:**
   - Toggle **ON**
   - **Color:** `#FFFFFF` (white)
   - **Text size:** 12 pt
3. **General** → **Effects:**
   - **Background:** `#1a1a1a`
   - **Visual border:** `#FFD700`, 2px

### **4.4 Position Card**
1. **X:** 1240 px
2. **Y:** 100 px
3. **Width:** 320 px
4. **Height:** 120 px

✅ **Checkpoint:** Card showing ~24.4M votes

---

## Step 5: Create KPI Card 2 - Avg Duration

### **5.1 Duplicate Card**
1. Copy Total Votes card (Ctrl+C)
2. Paste (Ctrl+V)

### **5.2 Replace Measure**
1. Remove `Total Votes`
2. Add `_Measures[Avg Duration]`

### **5.3 Position Card**
1. **X:** 1580 px
2. **Y:** 100 px
3. **Width:** 300 px
4. **Height:** 120 px

✅ **Checkpoint:** Card showing ~124 minutes

---

## Step 6: Create Regional Comparison Chart

### **6.1 Insert Clustered Column Chart**
1. Click blank area
2. Add **Clustered column chart**

### **6.2 Add Fields**
1. **X-axis:** Drag `DIM_LANGUAGE[region]`
2. **Y-axis:** Drag `_Measures[Total Movies]`
3. **Legend:** Drag `DIM_RATING[rating_category]`

### **6.3 Format Chart - Columns**
1. **Visual** → **Columns**
2. **Spacing:** 15%
3. **Inner padding:** 10%

### **6.4 Format Chart - Data Colors**
1. **Visual** → **Data colors**
2. Set colors:
   - Excellent: `#FFD700` (gold)
   - Good: `#4169E1` (blue)
   - Average: `#808080` (gray)
   - Poor: `#DC143C` (red)

### **6.5 Format Chart - X-axis**
1. **Visual** → **X-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 11 pt
4. **Title:** OFF

### **6.6 Format Chart - Y-axis**
1. **Visual** → **Y-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 10 pt
4. **Display units:** Thousands (K)
5. **Title:** OFF

### **6.7 Format Chart - Legend**
1. **Visual** → **Legend**
2. **Position:** Top
3. **Color:** `#FFFFFF` (white)
4. **Text size:** 10 pt

### **6.8 Format Chart - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#4169E1`, 2px

### **6.9 Format Chart - Title**
1. **General** → **Title**
2. **Title text:** "Regional Comparison by Quality"
3. **Font color:** `#4169E1`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **6.10 Position Chart**
1. **X:** 40 px
2. **Y:** 540 px
3. **Width:** 600 px
4. **Height:** 280 px

✅ **Checkpoint:** Clustered columns showing regions

---

## Step 7: Create Genre Distribution Chart

### **7.1 Insert Stacked Bar Chart**
1. Click blank area
2. Add **Stacked bar chart** (horizontal)

### **7.2 Add Fields**
1. **Y-axis:** Drag `DIM_LANGUAGE[language_name]`
2. **X-axis:** Drag `_Measures[Total Movies]`
3. **Legend:** Drag `DIM_GENRE[primary_genre]`

### **7.3 Add Top N Filter**
1. In **Filters** pane, find `language_name`
2. **Filter type:** Top N
3. **Show items:** Top 8
4. **By value:** Total Movies
5. Click **Apply filter**

### **7.4 Format Chart - Bars**
1. **Visual** → **Columns**
2. **Spacing:** 10%

### **7.5 Format Chart - Data Colors**
1. **Visual** → **Data colors**
2. Let Power BI auto-assign colors or set:
   - Drama: `#DC143C` (red)
   - Action: `#FFD700` (gold)
   - Romance: `#FF69B4` (pink)
   - Comedy: `#32CD32` (green)
   - Thriller: `#4169E1` (blue)

### **7.6 Format Chart - Y-axis**
1. **Visual** → **Y-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 11 pt
4. **Title:** OFF

### **7.7 Format Chart - X-axis**
1. **Visual** → **X-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 10 pt
4. **Display units:** Thousands (K)
5. **Title:** OFF

### **7.8 Format Chart - Legend**
1. **Visual** → **Legend**
2. **Position:** Right
3. **Color:** `#FFFFFF` (white)
4. **Text size:** 9 pt

### **7.9 Format Chart - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#DC143C`, 2px

### **7.10 Format Chart - Title**
1. **General** → **Title**
2. **Title text:** "Genre Distribution by Language"
3. **Font color:** `#DC143C`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **7.11 Position Chart**
1. **X:** 660 px
2. **Y:** 540 px
3. **Width:** 1220 px
4. **Height:** 280 px

✅ **Checkpoint:** Stacked bars showing genre mix per language

---

## Step 8: Create Vote Trends Line Chart

### **8.1 Insert Line Chart**
1. Click blank area
2. Add **Line chart**

### **8.2 Add Fields**
1. **X-axis:** Drag `FCT_MOVIES[RELEASE_YEAR]`
2. **Y-axis:** Drag `_Measures[Total Votes]`
3. **Legend:** Drag `DIM_LANGUAGE[language_name]`

### **8.3 Add Top N Filter**
1. In **Filters** pane, find `language_name`
2. **Filter type:** Top N
3. **Show items:** Top 5
4. **By value:** Total Votes
5. Click **Apply filter**

### **8.4 Format Chart - Lines**
1. **Visual** → **Lines**
2. **Stroke width:** 2 px
3. **Line style:** Solid

### **8.5 Format Chart - Data Colors**
1. **Visual** → **Data colors**
2. Set colors:
   - Hindi: `#FFD700` (gold)
   - Tamil: `#DC143C` (red)
   - Telugu: `#4169E1` (blue)
   - Malayalam: `#32CD32` (green)
   - Bengali: `#FF8C00` (orange)

### **8.6 Format Chart - X-axis**
1. **Visual** → **X-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 9 pt
4. **Title:** OFF

### **8.7 Format Chart - Y-axis**
1. **Visual** → **Y-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 9 pt
4. **Display units:** Millions (M)
5. **Title:** OFF

### **8.8 Format Chart - Legend**
1. **Visual** → **Legend**
2. **Position:** Right
3. **Color:** `#FFFFFF` (white)
4. **Text size:** 9 pt

### **8.9 Format Chart - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#32CD32`, 2px

### **8.10 Format Chart - Title**
1. **General** → **Title**
2. **Title text:** "Vote Trends by Language Over Time"
3. **Font color:** `#32CD32`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **8.11 Position Chart**
1. **X:** 40 px
2. **Y:** 840 px
3. **Width:** 1840 px
4. **Height:** 180 px

✅ **Checkpoint:** Line chart showing vote trends

---

## Step 9: Add Regional Insights Text

### **9.1 Insert Text Box**
1. **Insert** tab → **Text box**

### **9.2 Add Content**
Type:
```
🌏 Regional Insights: North India (Hindi) dominates with 15K+ movies | South shows strong quality with Tamil & Telugu averaging 6.4+ ratings | Regional cinema contributes 67% of total production
```

### **9.3 Format Text**
1. **Font:** Segoe UI
2. **Size:** 11 pt
3. **Color:** `#FFFFFF` (white)
4. **Alignment:** Left

### **9.4 Format Background**
1. **Format** → **Shape** → **Fill:** `#1a1a1a`
2. **Format** → **Shape** → **Border:** `#808080`, 1px

### **9.5 Position Text Box**
1. **X:** 40 px
2. **Y:** 1040 px
3. **Width:** 1840 px
4. **Height:** 40 px

✅ **Checkpoint:** Insights text at bottom

---

## Step 10: Verify Synced Slicers

The Era and Region slicers from Page 1 should already be synced to this page.

### **10.1 Check Sync Slicers**
1. Go to **View** tab → **Sync slicers**
2. Verify both slicers show:
   - **Sync:** Checked for Page 2
   - **Visible:** Checked for Page 2

If not visible, you can add them manually following the same steps as Page 1.

✅ **Checkpoint:** Slicers work across both pages

---

## Step 11: Configure Interactivity

### **11.1 Set Cross-Filtering**
1. Click on **Matrix**
2. **Format** tab → **Edit interactions**
3. Ensure other visuals have **Filter** icon selected
4. Click **Edit interactions** again to exit

### **11.2 Test Interactions**
1. Click on **Hindi** in matrix → Other visuals should filter
2. Select **South** in Region slicer → Should show Tamil/Telugu data
3. Clear selections to reset

✅ **Checkpoint:** All visuals interact correctly

---

## Step 12: Final Touches

### **12.1 Align Visuals**
1. Select multiple visuals (Ctrl+Click)
2. **Format** tab → **Align** → **Align left**
3. **Format** tab → **Distribute** → **Distribute vertically**

### **12.2 Save Your Work**
1. **File** → **Save** (or Ctrl+S)

✅ **Checkpoint:** Page 2 complete and saved!

---

## 🎉 Page 2 Complete!

### **What You Built:**
✅ Language performance matrix with conditional formatting  
✅ Regional comparison by quality  
✅ Genre distribution analysis  
✅ Vote trends over time  
✅ 2 KPI cards  
✅ Regional insights  
✅ Full interactivity  

### **Your Page Should Look Like:**
- Black background (#0a0a0a)
- Gold header "Regional Industries Analysis"
- Matrix with gold conditional formatting
- 2 gold KPI cards
- 3 charts (blue, red, green borders)
- Insights text at bottom

---

## 📸 Quick Visual Checklist

- [ ] Header: Gold "Regional Industries Analysis"
- [ ] Matrix with language data (gold border)
- [ ] 2 KPI cards (Total Votes, Avg Duration)
- [ ] Regional comparison chart (blue border)
- [ ] Genre distribution chart (red border)
- [ ] Vote trends chart (green border)
- [ ] Insights text at bottom
- [ ] All visuals have proper borders
- [ ] Black background throughout

---

## ➡️ Next Steps

**Page 2 is done!** Ready to build Page 3?

**Page 3: Time Intelligence** will include:
- Era timeline visualization
- Decade-by-decade analysis
- Growth trends
- Historical insights

**Save your work and let me know when you're ready for Page 3!** 🎬📊✨
