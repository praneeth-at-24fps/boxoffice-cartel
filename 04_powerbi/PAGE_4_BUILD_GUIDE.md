# ⭐ Page 4: Quality & Discovery - Step-by-Step Build Guide

## Complete Instructions for Building Page 4

This guide will walk you through creating Page 4 of your BoxOffice CARTEL dashboard, focusing on quality metrics, hidden gems, and blockbuster analysis.

---

## 📋 What You'll Build

**Page 4: Quality & Discovery**
- 1 Scatter Chart (Quality vs Popularity)
- 1 Donut Chart (Rating Distribution)
- 1 Table (Hidden Gems List)
- 1 Clustered Bar Chart (Top Blockbusters)
- 3 KPI Cards (Blockbusters, Quality Score, Hidden Gems)
- 1 Slicer (Rating Category)
- 1 Text Box (Discovery Insights)

**Time to complete:** 35-45 minutes

---

## 📐 Visual Layout Reference

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│ (40, 20)                                                                                │
│ Quality & Discovery Analysis                                1920 x 1080 px              │
├─────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                         │
│ (40, 100)          (380, 100)         (720, 100)         (1060, 100)                   │
│ ┌──────────┐      ┌──────────┐       ┌──────────┐       ┌──────────────────┐          │
│ │   376    │      │   20.7   │       │  1,797   │       │ Rating Category  │          │
│ │Blockbust │      │ Quality  │       │  Hidden  │       │ □ Excellent      │          │
│ │   ers    │      │  Score   │       │   Gems   │       │ □ Good           │          │
│ │ 320x120  │      │ 320x120  │       │ 320x120  │       │ □ Average        │          │
│ └──────────┘      └──────────┘       └──────────┘       │ □ Poor           │          │
│                                                           │  820 x 180       │          │
│                                                           └──────────────────┘          │
│                                                                                         │
│ (40, 300)                              (660, 300)                                      │
│ ┌────────────────────────────────┐    ┌──────────────────────────────────────┐        │
│ │ Quality vs Popularity          │    │ Rating Distribution                  │        │
│ │                                │    │                                      │        │
│ │  Scatter Plot                  │    │  ████ Excellent                      │        │
│ │  Rating vs Votes               │    │  ████ Good                           │        │
│ │                                │    │  ████ Average                        │        │
│ │  600 x 280                     │    │  ████ Poor                           │        │
│ │                                │    │                                      │        │
│ └────────────────────────────────┘    │  1220 x 280                          │        │
│                                        │  Donut Chart                         │        │
│                                        └──────────────────────────────────────┘        │
│                                                                                         │
│ (40, 600)                              (660, 600)                                      │
│ ┌────────────────────────────────┐    ┌──────────────────────────────────────┐        │
│ │ Hidden Gems                    │    │ Top Blockbusters                     │        │
│ │ ┌──────┬──────┬──────┬──────┐ │    │                                      │        │
│ │ │Title │Rating│Votes │Lang  │ │    │  Movie 1  ████████████               │        │
│ │ ├──────┼──────┼──────┼──────┤ │    │  Movie 2  ███████████                │        │
│ │ │...   │ 8.5  │ 125  │Hindi │ │    │  Movie 3  ██████████                 │        │
│ │ └──────┴──────┴──────┴──────┘ │    │                                      │        │
│ │                                │    │  1220 x 380                          │        │
│ │  600 x 380                     │    │  Clustered Bar                       │        │
│ │  Table                         │    └──────────────────────────────────────┘        │
│ └────────────────────────────────┘                                                     │
│                                                                                         │
│ (40, 1000)                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────────────────┐ │
│ │ 💎 Discovery Insights: 376 blockbusters identified | 1,797 hidden gems...         │ │
│ │ 1840 x 80                                                                          │ │
│ └───────────────────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

### **Position Summary Table:**

| Visual | X | Y | Width | Height | Color Theme |
|--------|---|---|-------|--------|-------------|
| **Header** | 40 | 20 | 800 | 60 | Gold/White |
| **KPI 1: Blockbusters** | 40 | 100 | 320 | 120 | Gold border |
| **KPI 2: Quality Score** | 380 | 100 | 320 | 120 | Blue border |
| **KPI 3: Hidden Gems** | 720 | 100 | 320 | 120 | Purple border |
| **Rating Slicer** | 1060 | 100 | 820 | 180 | Gold border |
| **Quality vs Popularity** | 40 | 300 | 600 | 280 | Blue border |
| **Rating Distribution** | 660 | 300 | 1220 | 280 | Gold border |
| **Hidden Gems Table** | 40 | 600 | 600 | 380 | Purple border |
| **Top Blockbusters** | 660 | 600 | 1220 | 380 | Red border |
| **Insights Text** | 40 | 1000 | 1840 | 80 | Gray border |

---

## Step 1: Create New Page

### **1.1 Add New Page**
1. Click the **➕ (plus icon)** at the bottom
2. A new page appears

### **1.2 Rename Page**
1. **Right-click** on the new page tab
2. Select **"Rename Page"**
3. Type: `4. Quality & Discovery`
4. Press **Enter**

✅ **Checkpoint:** You should see "4. Quality & Discovery" at the bottom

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
2. Type: `Quality & Discovery Analysis`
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

## Step 3: Create KPI Cards

### **3.1 KPI Card 1 - Blockbusters**

#### **Insert Card**
1. Click blank area
2. Add **Card** visual

#### **Add Measure**
1. Drag `_Measures[Blockbusters]` to the card

#### **Format Card**
1. **Callout value:**
   - **Color:** `#FFD700` (gold)
   - **Font:** Segoe UI Bold
   - **Text size:** 40 pt
   - **Display units:** None
   - **Value decimal places:** 0
2. **Category label:**
   - Toggle **ON**
   - **Text:** "Blockbusters"
   - **Color:** `#FFFFFF` (white)
   - **Text size:** 12 pt
3. **General** → **Effects:**
   - **Background:** `#1a1a1a`
   - **Visual border:** `#FFD700`, 2px

#### **Position Card**
1. **X:** 40 px
2. **Y:** 100 px
3. **Width:** 320 px
4. **Height:** 120 px

✅ **Checkpoint:** Card showing 376 blockbusters

---

### **3.2 KPI Card 2 - Quality Score**

#### **Duplicate & Modify**
1. Copy Blockbusters card (Ctrl+C, Ctrl+V)
2. Remove `Blockbusters`
3. Add `_Measures[Quality Score]`

#### **Format Card**
1. **Callout value color:** `#4169E1` (blue)
2. **Category label:** "Quality Score"
3. **Value decimal places:** 1
4. **Visual border:** `#4169E1`, 2px

#### **Position Card**
1. **X:** 380 px
2. **Y:** 100 px
3. **Width:** 320 px
4. **Height:** 120 px

✅ **Checkpoint:** Card showing 20.7 quality score

---

### **3.3 KPI Card 3 - Hidden Gems**

#### **Duplicate & Modify**
1. Copy Quality Score card
2. Replace with `_Measures[Hidden Gems]`

#### **Format Card**
1. **Callout value color:** `#9370DB` (purple)
2. **Category label:** "Hidden Gems"
3. **Value decimal places:** 0
4. **Visual border:** `#9370DB`, 2px

#### **Position Card**
1. **X:** 720 px
2. **Y:** 100 px
3. **Width:** 320 px
4. **Height:** 120 px

✅ **Checkpoint:** Card showing 1,797 hidden gems

---

## Step 4: Create Rating Category Slicer

### **4.1 Insert Slicer**
1. Click blank area
2. Add **Slicer** visual

### **4.2 Add Field**
1. Drag `DIM_RATING[rating_category]` to the slicer

### **4.3 Format Slicer - Style**
1. **Format visual** → **Visual** → **Slicer settings**
2. **Style:** Vertical list
3. **Selection:** Multi-select with Ctrl

### **4.4 Format Slicer - Values**
1. **Visual** → **Values**
2. **Font color:** `#FFFFFF` (white)
3. **Font:** Segoe UI
4. **Text size:** 12 pt

### **4.5 Format Slicer - Background**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#FFD700`, 2px

### **4.6 Format Slicer - Title**
1. **General** → **Title**
2. **Title text:** "Filter by Rating Category"
3. **Font color:** `#FFD700`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **4.7 Position Slicer**
1. **X:** 1060 px
2. **Y:** 100 px
3. **Width:** 820 px
4. **Height:** 180 px

✅ **Checkpoint:** Rating slicer with 4 categories

---

## Step 5: Create Quality vs Popularity Scatter Chart

### **5.1 Insert Scatter Chart**
1. Click blank area
2. Add **Scatter chart**

### **5.2 Add Fields**
1. **X-axis:** Drag `FCT_MOVIES[IMDB_RATING]`
2. **Y-axis:** Drag `FCT_MOVIES[IMDB_VOTES]`
3. **Legend:** Drag `DIM_RATING[rating_category]`
4. **Size:** Drag `_Measures[Total Movies]`

### **5.3 Format Chart - Data Colors**
1. **Visual** → **Data colors**
2. Set colors:
   - Excellent: `#FFD700` (gold)
   - Good: `#4169E1` (blue)
   - Average: `#808080` (gray)
   - Poor: `#DC143C` (red)

### **5.4 Format Chart - Markers**
1. **Visual** → **Markers**
2. **Transparency:** 50%

### **5.5 Format Chart - X-axis**
1. **Visual** → **X-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 10 pt
4. **Title:** "IMDB Rating"
5. **Title color:** `#FFFFFF`
6. **Title size:** 11 pt

### **5.6 Format Chart - Y-axis**
1. **Visual** → **Y-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 10 pt
4. **Display units:** Thousands (K)
5. **Title:** "IMDB Votes"
6. **Title color:** `#FFFFFF`
7. **Title size:** 11 pt

### **5.7 Format Chart - Legend**
1. **Visual** → **Legend**
2. **Position:** Top
3. **Color:** `#FFFFFF` (white)
4. **Text size:** 10 pt

### **5.8 Format Chart - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#4169E1`, 2px

### **5.9 Format Chart - Title**
1. **General** → **Title**
2. **Title text:** "Quality vs Popularity Matrix"
3. **Font color:** `#4169E1`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **5.10 Position Chart**
1. **X:** 40 px
2. **Y:** 300 px
3. **Width:** 600 px
4. **Height:** 280 px

✅ **Checkpoint:** Scatter chart showing rating vs votes

---

## Step 6: Create Rating Distribution Donut Chart

### **6.1 Insert Donut Chart**
1. Click blank area
2. Add **Donut chart**

### **6.2 Add Fields**
1. **Legend:** Drag `DIM_RATING[rating_category]`
2. **Values:** Drag `_Measures[Total Movies]`

### **6.3 Format Chart - Data Colors**
1. **Visual** → **Data colors**
2. Set colors:
   - Excellent: `#FFD700` (gold)
   - Good: `#4169E1` (blue)
   - Average: `#808080` (gray)
   - Poor: `#DC143C` (red)

### **6.4 Format Chart - Detail Labels**
1. **Visual** → **Detail labels:** ON
2. **Label contents:** Category, Percentage
3. **Color:** `#FFFFFF` (white)
4. **Text size:** 11 pt

### **6.5 Format Chart - Legend**
1. **Visual** → **Legend**
2. **Position:** Right
3. **Color:** `#FFFFFF` (white)
4. **Text size:** 11 pt

### **6.6 Format Chart - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#FFD700`, 2px

### **6.7 Format Chart - Title**
1. **General** → **Title**
2. **Title text:** "Rating Distribution"
3. **Font color:** `#FFD700`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **6.8 Position Chart**
1. **X:** 660 px
2. **Y:** 300 px
3. **Width:** 1220 px
4. **Height:** 280 px

✅ **Checkpoint:** Donut chart showing rating breakdown

---

## Step 7: Create Hidden Gems Table

### **7.1 Insert Table**
1. Click blank area
2. Add **Table** visual

### **7.2 Add Fields**
1. **Columns:** 
   - Drag `FCT_MOVIES[MOVIE_TITLE]`
   - Drag `FCT_MOVIES[IMDB_RATING]`
   - Drag `FCT_MOVIES[IMDB_VOTES]`
   - Drag `DIM_LANGUAGE[language_name]`

### **7.3 Add Filter for Hidden Gems**
1. In **Filters** pane, add a filter:
2. **FCT_MOVIES[IMDB_RATING]** >= 7.5
3. **FCT_MOVIES[IMDB_VOTES]** < 1000
4. Click **Apply filter**

### **7.4 Sort Table**
1. Click on **IMDB_RATING** column header
2. Sort descending (highest ratings first)

### **7.5 Format Table - Grid**
1. **Visual** → **Grid**
2. **Vertical grid:** ON
   - **Color:** `#333333` (dark gray)
   - **Width:** 1 px
3. **Horizontal grid:** ON
   - **Color:** `#333333`
   - **Width:** 1 px

### **7.6 Format Table - Column Headers**
1. **Visual** → **Column headers**
2. **Font color:** `#9370DB` (purple)
3. **Background color:** `#1a1a1a`
4. **Font:** Segoe UI Bold
5. **Text size:** 11 pt

### **7.7 Format Table - Values**
1. **Visual** → **Values**
2. **Font color:** `#FFFFFF` (white)
3. **Background color:** `#0a0a0a` (black)
4. **Text size:** 10 pt

### **7.8 Format Table - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#9370DB`, 2px

### **7.9 Format Table - Title**
1. **General** → **Title**
2. **Title text:** "Hidden Gems (High Rating, Low Votes)"
3. **Font color:** `#9370DB`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **7.10 Position Table**
1. **X:** 40 px
2. **Y:** 600 px
3. **Width:** 600 px
4. **Height:** 380 px

✅ **Checkpoint:** Table showing hidden gems

---

## Step 8: Create Top Blockbusters Chart

### **8.1 Insert Clustered Bar Chart**
1. Click blank area
2. Add **Clustered bar chart** (horizontal)

### **8.2 Add Fields**
1. **Y-axis:** Drag `FCT_MOVIES[MOVIE_TITLE]`
2. **X-axis:** Drag `FCT_MOVIES[IMDB_VOTES]`
3. **Legend:** Drag `DIM_RATING[rating_category]`

### **8.3 Add Top N Filter**
1. In **Filters** pane, find `MOVIE_TITLE`
2. **Filter type:** Top N
3. **Show items:** Top 15
4. **By value:** IMDB_VOTES
5. Click **Apply filter**

### **8.4 Format Chart - Bars**
1. **Visual** → **Columns**
2. **Spacing:** 10%

### **8.5 Format Chart - Data Colors**
1. **Visual** → **Data colors**
2. Set colors:
   - Excellent: `#FFD700` (gold)
   - Good: `#4169E1` (blue)
   - Average: `#808080` (gray)
   - Poor: `#DC143C` (red)

### **8.6 Format Chart - Data Labels**
1. **Visual** → **Data labels:** ON
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 9 pt
4. **Display units:** Millions (M)

### **8.7 Format Chart - Y-axis**
1. **Visual** → **Y-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 10 pt
4. **Title:** OFF

### **8.8 Format Chart - X-axis**
1. **Visual** → **X-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 9 pt
4. **Display units:** Millions (M)
5. **Title:** OFF

### **8.9 Format Chart - Legend**
1. **Visual** → **Legend**
2. **Position:** Top
3. **Color:** `#FFFFFF` (white)
4. **Text size:** 9 pt

### **8.10 Format Chart - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#DC143C`, 2px

### **8.11 Format Chart - Title**
1. **General** → **Title**
2. **Title text:** "Top Blockbusters by Votes"
3. **Font color:** `#DC143C`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **8.12 Position Chart**
1. **X:** 660 px
2. **Y:** 600 px
3. **Width:** 1220 px
4. **Height:** 380 px

✅ **Checkpoint:** Bar chart showing top movies

---

## Step 9: Add Discovery Insights Text

### **9.1 Insert Text Box**
1. **Insert** tab → **Text box**

### **9.2 Add Content**
Type:
```
💎 Discovery Insights: 376 blockbusters (Superstar tier) identified with massive audience reach | Quality Score of 20.7 indicates strong overall cinema standards | 1,797 hidden gems discovered - critically acclaimed films with rating ≥7.5 but <1K votes | Excellent-rated movies represent 4.8% of total production | 47% of movies fall in Good category (6.0-7.4 rating)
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
2. **Y:** 1000 px
3. **Width:** 1840 px
4. **Height:** 80 px

✅ **Checkpoint:** Insights text at bottom

---

## Step 10: Configure Interactivity

### **10.1 Set Cross-Filtering**
1. Click on **Rating Slicer**
2. **Format** tab → **Edit interactions**
3. Ensure all visuals have **Filter** icon selected
4. Click **Edit interactions** again to exit

### **10.2 Test Interactions**
1. Select **"Excellent"** in slicer → Should show only top-rated content
2. Click on a bubble in scatter chart → Other visuals should filter
3. Clear selections to reset

✅ **Checkpoint:** All visuals interact correctly

---

## Step 11: Final Touches

### **11.1 Align Visuals**
1. Select the 3 KPI cards (Ctrl+Click)
2. **Format** tab → **Align** → **Align top**
3. **Format** tab → **Distribute** → **Distribute horizontally**

### **11.2 Verify Positions**
Double-check all visuals are properly positioned using the position table above

### **11.3 Save Your Work**
1. **File** → **Save** (or Ctrl+S)

✅ **Checkpoint:** Page 4 complete and saved!

---

## 🎉 Page 4 Complete!

### **What You Built:**
✅ 3 Quality-focused KPI cards  
✅ Quality vs Popularity scatter chart  
✅ Rating distribution donut chart  
✅ Hidden gems discovery table  
✅ Top blockbusters ranking  
✅ Rating category filter  
✅ Discovery insights  
✅ Full interactivity  

### **Your Page Should Look Like:**
- Black background (#0a0a0a)
- Gold header "Quality & Discovery Analysis"
- 3 color-coded KPI cards (gold, blue, purple)
- Blue scatter chart for quality analysis
- Gold donut chart for rating distribution
- Purple table for hidden gems
- Red bar chart for blockbusters
- Insights text at bottom

---

## 📸 Quick Visual Checklist

- [ ] Header: Gold "Quality & Discovery Analysis"
- [ ] 3 KPI cards (Blockbusters, Quality Score, Hidden Gems)
- [ ] Rating category slicer (gold border)
- [ ] Quality vs Popularity scatter (blue border)
- [ ] Rating distribution donut (gold border)
- [ ] Hidden gems table (purple border)
- [ ] Top blockbusters bar chart (red border)
- [ ] Discovery insights text at bottom
- [ ] All visuals have proper borders
- [ ] Black background throughout

---

## 🎊 Dashboard Complete!

**Congratulations!** You've built all 4 pages of the BoxOffice CARTEL dashboard:

✅ **Page 1: Executive Overview** - High-level metrics and KPIs  
✅ **Page 2: Regional Industries** - Language and regional analysis  
✅ **Page 3: Time Intelligence** - Historical trends and eras  
✅ **Page 4: Quality & Discovery** - Quality metrics and hidden gems  

---

## 📋 Final Steps

### **1. Apply Theme Across All Pages**
1. Go to **View** tab → **Themes**
2. Ensure "Cinema Dark" theme is applied
3. Verify consistency across all pages

### **2. Test Navigation**
1. Click through all 4 pages
2. Test slicers on each page
3. Verify cross-page filtering works

### **3. Final Save**
1. **File** → **Save As**
2. Name: `BoxOffice_CARTEL_Dashboard.pbix`
3. Save to your project folder

### **4. Publish (Optional)**
1. **Home** tab → **Publish**
2. Select workspace
3. Share with stakeholders

---

## 🌟 What You've Accomplished

You've created a **professional, production-ready Power BI dashboard** featuring:

- **46,093 movies** analyzed
- **4 comprehensive pages** with 30+ visuals
- **15 DAX measures** for business intelligence
- **Star schema** data model
- **Interactive filtering** across all pages
- **Cinema Dark theme** with consistent branding
- **Historical analysis** spanning 111 years (1913-2024)
- **Regional insights** across 19 languages
- **Quality metrics** and discovery features

---

## 🎬 **Your Dashboard is Ready!**

**Save your work and enjoy exploring Indian cinema data!** 📊✨

**Need help with anything else? Let me know!** 🚀
