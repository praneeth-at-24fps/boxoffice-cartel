# ⏰ Page 3: Time Intelligence - Step-by-Step Build Guide

## Complete Instructions for Building Page 3

This guide will walk you through creating Page 3 of your BoxOffice CARTEL dashboard, focusing on temporal analysis and historical trends in Indian cinema.

---

## 📋 What You'll Build

**Page 3: Time Intelligence**
- 1 Area Chart (Cinema Growth Timeline)
- 1 Clustered Column Chart (Movies by Era)
- 1 Line Chart (Decade-by-Decade Growth)
- 1 Ribbon Chart (Era Transitions)
- 4 KPI Cards (Era-specific movie counts)
- 1 Slicer (Era Filter)
- 1 Text Box (Historical Insights)

**Time to complete:** 40-50 minutes

---

## 📐 Visual Layout Reference

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│ (40, 20)                                                                                │
│ Time Intelligence & Historical Analysis                         1920 x 1080 px          │
├─────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                         │
│ (40, 100)          (340, 100)         (640, 100)         (940, 100)                    │
│ ┌──────────┐      ┌──────────┐       ┌──────────┐       ┌──────────┐                  │
│ │   978    │      │  6,406   │       │  15,236  │       │  23,473  │                  │
│ │ Silent   │      │ Golden   │       │  Modern  │       │Contemporary│                │
│ │   Era    │      │   Age    │       │   Era    │       │            │                │
│ │ 280x120  │      │ 280x120  │       │ 280x120  │       │  280x120   │                │
│ └──────────┘      └──────────┘       └──────────┘       └──────────┘                  │
│                                                                                         │
│ (1260, 100)                                                                            │
│ ┌────────────────┐                                                                     │
│ │ Era Slicer     │                                                                     │
│ │ □ Silent Era   │                                                                     │
│ │ □ Golden Age   │                                                                     │
│ │ □ Modern Era   │                                                                     │
│ │ □ Contemporary │                                                                     │
│ │  620 x 180     │                                                                     │
│ └────────────────┘                                                                     │
│                                                                                         │
│ (40, 300)                                                                              │
│ ┌───────────────────────────────────────────────────────────────────────────────────┐ │
│ │ Cinema Growth Timeline (1913-2024)                                                 │ │
│ │                                                                                    │ │
│ │  1840 x 240                                                                        │ │
│ │  Area Chart                                                                        │ │
│ └───────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                         │
│ (40, 560)                              (660, 560)                                      │
│ ┌────────────────────────────────┐    ┌──────────────────────────────────────┐        │
│ │ Movies by Era                  │    │ Decade-by-Decade Growth              │        │
│ │                                │    │                                      │        │
│ │  ████ Silent ████ Golden       │    │  1910s ████                          │        │
│ │  ████ Modern ████ Contemporary │    │  1920s ████                          │        │
│ │                                │    │  ...   ████                          │        │
│ │  600 x 240                     │    │                                      │        │
│ │  Clustered Column              │    │  1220 x 240                          │        │
│ └────────────────────────────────┘    │  Line Chart                          │        │
│                                        └──────────────────────────────────────┘        │
│                                                                                         │
│ (40, 820)                                                                              │
│ ┌───────────────────────────────────────────────────────────────────────────────────┐ │
│ │ Era Transitions & Dominance (Ribbon Chart)                                        │ │
│ │                                                                                    │ │
│ │  1840 x 180                                                                        │ │
│ └───────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                         │
│ (40, 1020)                                                                             │
│ ┌───────────────────────────────────────────────────────────────────────────────────┐ │
│ │ 📅 Historical Insights: Silent Era (1913-1939) laid foundation | Golden Age...    │ │
│ │ 1840 x 60                                                                          │ │
│ └───────────────────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

### **Position Summary Table:**

| Visual | X | Y | Width | Height | Color Theme |
|--------|---|---|-------|--------|-------------|
| **Header** | 40 | 20 | 900 | 60 | Gold/White |
| **KPI 1: Silent Era** | 40 | 100 | 280 | 120 | Gray border |
| **KPI 2: Golden Age** | 340 | 100 | 280 | 120 | Gold border |
| **KPI 3: Modern Era** | 640 | 100 | 280 | 120 | Blue border |
| **KPI 4: Contemporary** | 940 | 100 | 280 | 120 | Green border |
| **Era Slicer** | 1260 | 100 | 620 | 180 | Gold border |
| **Growth Timeline** | 40 | 300 | 1840 | 240 | Blue border |
| **Movies by Era** | 40 | 560 | 600 | 240 | Gold border |
| **Decade Growth** | 660 | 560 | 1220 | 240 | Red border |
| **Era Transitions** | 40 | 820 | 1840 | 180 | Purple border |
| **Insights Text** | 40 | 1020 | 1840 | 60 | Gray border |

---

## Step 1: Create New Page

### **1.1 Add New Page**
1. Click the **➕ (plus icon)** at the bottom
2. A new page appears

### **1.2 Rename Page**
1. **Right-click** on the new page tab
2. Select **"Rename Page"**
3. Type: `3. Time Intelligence`
4. Press **Enter**

✅ **Checkpoint:** You should see "3. Time Intelligence" at the bottom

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
2. Type: `Time Intelligence & Historical Analysis`
3. Format:
   - **Font:** Segoe UI Bold
   - **Size:** 28 pt
   - **Color:** `#FFD700` (gold)
   - **Alignment:** Left
4. Position:
   - **X:** 40 px
   - **Y:** 20 px
   - **Width:** 900 px
   - **Height:** 60 px

✅ **Checkpoint:** Gold header at top

---

## Step 3: Create Era KPI Cards

### **3.1 KPI Card 1 - Silent Era Movies**

#### **Insert Card**
1. Click blank area
2. Add **Card** visual

#### **Add Measure**
1. Drag `_Measures[Silent Era Movies]` to the card

#### **Format Card**
1. **Callout value:**
   - **Color:** `#808080` (gray)
   - **Font:** Segoe UI Bold
   - **Text size:** 40 pt
   - **Display units:** None
   - **Value decimal places:** 0
2. **Category label:**
   - Toggle **ON**
   - **Text:** "Silent Era (1913-1939)"
   - **Color:** `#FFFFFF` (white)
   - **Text size:** 11 pt
3. **General** → **Effects:**
   - **Background:** `#1a1a1a`
   - **Visual border:** `#808080`, 2px

#### **Position Card**
1. **X:** 40 px
2. **Y:** 100 px
3. **Width:** 280 px
4. **Height:** 120 px

✅ **Checkpoint:** Card showing 978 movies

---

### **3.2 KPI Card 2 - Golden Age Movies**

#### **Duplicate & Modify**
1. Copy Silent Era card (Ctrl+C, Ctrl+V)
2. Remove `Silent Era Movies`
3. Add `_Measures[Golden Age Movies]`

#### **Format Card**
1. **Callout value color:** `#FFD700` (gold)
2. **Category label:** "Golden Age (1940-1980)"
3. **Visual border:** `#FFD700`, 2px

#### **Position Card**
1. **X:** 340 px
2. **Y:** 100 px
3. **Width:** 280 px
4. **Height:** 120 px

✅ **Checkpoint:** Card showing 6,406 movies

---

### **3.3 KPI Card 3 - Modern Era Movies**

#### **Duplicate & Modify**
1. Copy Golden Age card
2. Replace with `_Measures[Modern Era Movies]`

#### **Format Card**
1. **Callout value color:** `#4169E1` (blue)
2. **Category label:** "Modern Era (1981-2000)"
3. **Visual border:** `#4169E1`, 2px

#### **Position Card**
1. **X:** 640 px
2. **Y:** 100 px
3. **Width:** 280 px
4. **Height:** 120 px

✅ **Checkpoint:** Card showing 15,236 movies

---

### **3.4 KPI Card 4 - Contemporary Movies**

#### **Duplicate & Modify**
1. Copy Modern Era card
2. Replace with `_Measures[Contemporary Movies]`

#### **Format Card**
1. **Callout value color:** `#32CD32` (green)
2. **Category label:** "Contemporary (2001-2024)"
3. **Visual border:** `#32CD32`, 2px

#### **Position Card**
1. **X:** 940 px
2. **Y:** 100 px
3. **Width:** 280 px
4. **Height:** 120 px

✅ **Checkpoint:** Card showing 23,473 movies

---

## Step 4: Create Era Slicer

### **4.1 Insert Slicer**
1. Click blank area
2. Add **Slicer** visual

### **4.2 Add Field**
1. Drag `DIM_TIME[era]` to the slicer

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
2. **Title text:** "Filter by Era"
3. **Font color:** `#FFD700`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **4.7 Position Slicer**
1. **X:** 1260 px
2. **Y:** 100 px
3. **Width:** 620 px
4. **Height:** 180 px

✅ **Checkpoint:** Era slicer with 4 options

---

## Step 5: Create Cinema Growth Timeline

### **5.1 Insert Area Chart**
1. Click blank area
2. Add **Area chart**

### **5.2 Add Fields**
1. **X-axis:** Drag `FCT_MOVIES[RELEASE_YEAR]`
2. **Y-axis:** Drag `_Measures[Total Movies]`

> **Important:** Use `FCT_MOVIES[RELEASE_YEAR]` NOT `DIM_TIME[year]` to avoid the DateTime format issue

### **5.3 Format Chart - Area**
1. **Visual** → **Area**
2. **Color:** `#4169E1` (blue)
3. **Transparency:** 30%

### **5.4 Format Chart - Line**
1. **Visual** → **Lines**
2. **Stroke width:** 3 px
3. **Color:** `#4169E1` (blue)

### **5.5 Format Chart - X-axis**
1. **Visual** → **X-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 10 pt
4. **Title:** OFF

### **5.6 Format Chart - Y-axis**
1. **Visual** → **Y-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 10 pt
4. **Display units:** Thousands (K)
5. **Title:** OFF

### **5.7 Format Chart - Gridlines**
1. **Visual** → **Gridlines**
2. **Horizontal:** ON
   - **Color:** `#333333` (dark gray)
   - **Stroke width:** 1 px

### **5.8 Format Chart - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#4169E1`, 2px

### **5.9 Format Chart - Title**
1. **General** → **Title**
2. **Title text:** "Cinema Growth Timeline (1913-2024)"
3. **Font color:** `#4169E1`
4. **Font:** Segoe UI Bold
5. **Text size:** 16 pt

### **5.10 Position Chart**
1. **X:** 40 px
2. **Y:** 300 px
3. **Width:** 1840 px
4. **Height:** 240 px

✅ **Checkpoint:** Area chart showing growth over time

---

## Step 6: Create Movies by Era Chart

### **6.1 Insert Clustered Column Chart**
1. Click blank area
2. Add **Clustered column chart**

### **6.2 Add Fields**
1. **X-axis:** Drag `DIM_TIME[era]`
2. **Y-axis:** Drag `_Measures[Total Movies]`

### **6.3 Format Chart - Columns**
1. **Visual** → **Columns**
2. **Spacing:** 20%

### **6.4 Format Chart - Data Colors**
1. **Visual** → **Data colors**
2. Set colors by era:
   - Silent Era: `#808080` (gray)
   - Golden Age: `#FFD700` (gold)
   - Modern Era: `#4169E1` (blue)
   - Contemporary: `#32CD32` (green)

### **6.5 Format Chart - Data Labels**
1. **Visual** → **Data labels:** ON
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 12 pt
4. **Display units:** Thousands (K)

### **6.6 Format Chart - X-axis**
1. **Visual** → **X-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 11 pt
4. **Title:** OFF

### **6.7 Format Chart - Y-axis**
1. **Visual** → **Y-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 10 pt
4. **Display units:** Thousands (K)
5. **Title:** OFF

### **6.8 Format Chart - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#FFD700`, 2px

### **6.9 Format Chart - Title**
1. **General** → **Title**
2. **Title text:** "Movies by Era"
3. **Font color:** `#FFD700`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **6.10 Position Chart**
1. **X:** 40 px
2. **Y:** 560 px
3. **Width:** 600 px
4. **Height:** 240 px

✅ **Checkpoint:** Column chart showing 4 eras

---

## Step 7: Create Decade-by-Decade Growth Chart

### **7.1 Insert Line Chart**
1. Click blank area
2. Add **Line chart**

### **7.2 Add Fields**
1. **X-axis:** Drag `FCT_MOVIES[RELEASE_YEAR]`
2. **Y-axis:** Drag `_Measures[Total Movies]`

### **7.3 Add Decade Grouping**
1. Click dropdown on `RELEASE_YEAR` in X-axis
2. Select **"Don't summarize"** (to show individual years)
3. Or create bins for decades if preferred

### **7.4 Format Chart - Lines**
1. **Visual** → **Lines**
2. **Stroke width:** 3 px
3. **Color:** `#DC143C` (red)
4. **Line style:** Solid

### **7.5 Format Chart - Markers**
1. **Visual** → **Markers:** ON
2. **Shape:** Circle
3. **Size:** 4 pt

### **7.6 Format Chart - X-axis**
1. **Visual** → **X-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 9 pt
4. **Title:** OFF

### **7.7 Format Chart - Y-axis**
1. **Visual** → **Y-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 10 pt
4. **Display units:** Thousands (K)
5. **Title:** OFF

### **7.8 Format Chart - Gridlines**
1. **Visual** → **Gridlines**
2. **Horizontal:** ON
   - **Color:** `#333333`
   - **Stroke width:** 1 px

### **7.9 Format Chart - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#DC143C`, 2px

### **7.10 Format Chart - Title**
1. **General** → **Title**
2. **Title text:** "Decade-by-Decade Growth Trend"
3. **Font color:** `#DC143C`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **7.11 Position Chart**
1. **X:** 660 px
2. **Y:** 560 px
3. **Width:** 1220 px
4. **Height:** 240 px

✅ **Checkpoint:** Line chart showing decade trends

---

## Step 8: Create Era Transitions Ribbon Chart

### **8.1 Insert Ribbon Chart**
1. Click blank area
2. Add **Ribbon chart** (if available) or use **Stacked area chart** as alternative

### **8.2 Add Fields (Ribbon Chart)**
1. **Axis:** Drag `FCT_MOVIES[RELEASE_YEAR]`
2. **Legend:** Drag `DIM_TIME[era]`
3. **Values:** Drag `_Measures[Total Movies]`

**Alternative: Stacked Area Chart**
If Ribbon chart is not available:
1. Use **Stacked area chart**
2. Same field assignments

### **8.3 Format Chart - Colors**
1. **Visual** → **Data colors**
2. Set colors:
   - Silent Era: `#808080` (gray)
   - Golden Age: `#FFD700` (gold)
   - Modern Era: `#4169E1` (blue)
   - Contemporary: `#32CD32` (green)

### **8.4 Format Chart - X-axis**
1. **Visual** → **X-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 9 pt
4. **Title:** OFF

### **8.5 Format Chart - Y-axis**
1. **Visual** → **Y-axis**
2. **Color:** `#FFFFFF` (white)
3. **Text size:** 9 pt
4. **Display units:** Thousands (K)
5. **Title:** OFF

### **8.6 Format Chart - Legend**
1. **Visual** → **Legend**
2. **Position:** Right
3. **Color:** `#FFFFFF` (white)
4. **Text size:** 10 pt

### **8.7 Format Chart - Background & Border**
1. **General** → **Effects** → **Background:** `#1a1a1a`
2. **General** → **Effects** → **Visual border:** `#9370DB`, 2px (purple)

### **8.8 Format Chart - Title**
1. **General** → **Title**
2. **Title text:** "Era Transitions & Dominance"
3. **Font color:** `#9370DB`
4. **Font:** Segoe UI Bold
5. **Text size:** 14 pt

### **8.9 Position Chart**
1. **X:** 40 px
2. **Y:** 820 px
3. **Width:** 1840 px
4. **Height:** 180 px

✅ **Checkpoint:** Ribbon/stacked area showing era transitions

---

## Step 9: Add Historical Insights Text

### **9.1 Insert Text Box**
1. **Insert** tab → **Text box**

### **9.2 Add Content**
Type:
```
📅 Historical Insights: Silent Era (1913-1939) laid the foundation with 978 films | Golden Age (1940-1980) saw explosive growth to 6,406 movies | Modern Era (1981-2000) doubled production to 15,236 films | Contemporary period (2001-2024) shows unprecedented boom with 23,473 movies - 51% of all Indian cinema history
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
2. **Y:** 1020 px
3. **Width:** 1840 px
4. **Height:** 60 px

✅ **Checkpoint:** Insights text at bottom

---

## Step 10: Configure Interactivity

### **10.1 Set Cross-Filtering**
1. Click on **Era Slicer**
2. **Format** tab → **Edit interactions**
3. Ensure all visuals have **Filter** icon selected
4. Click **Edit interactions** again to exit

### **10.2 Test Era Slicer**
1. Select **"Golden Age"** → All visuals should filter
2. Select **"Contemporary"** → Should show 2001-2024 data
3. Clear selections to reset

### **10.3 Test KPI Cards**
1. Click on **Silent Era** card
2. Other visuals should highlight Silent Era data
3. Click again to deselect

✅ **Checkpoint:** All visuals interact correctly

---

## Step 11: Final Touches

### **11.1 Align Visuals**
1. Select the 4 KPI cards (Ctrl+Click)
2. **Format** tab → **Align** → **Align top**
3. **Format** tab → **Distribute** → **Distribute horizontally**

### **11.2 Verify Positions**
Double-check all visuals are properly positioned using the position table above

### **11.3 Save Your Work**
1. **File** → **Save** (or Ctrl+S)

✅ **Checkpoint:** Page 3 complete and saved!

---

## 🎉 Page 3 Complete!

### **What You Built:**
✅ 4 Era-specific KPI cards with color coding  
✅ Cinema growth timeline (1913-2024)  
✅ Movies by era comparison  
✅ Decade-by-decade growth trend  
✅ Era transitions visualization  
✅ Era filter slicer  
✅ Historical insights  
✅ Full interactivity  

### **Your Page Should Look Like:**
- Black background (#0a0a0a)
- Gold header "Time Intelligence & Historical Analysis"
- 4 color-coded KPI cards (gray, gold, blue, green)
- Blue area chart for timeline
- Gold column chart for eras
- Red line chart for decades
- Purple ribbon/stacked area for transitions
- Insights text at bottom

---

## 📸 Quick Visual Checklist

- [ ] Header: Gold "Time Intelligence & Historical Analysis"
- [ ] 4 KPI cards (Silent, Golden, Modern, Contemporary)
- [ ] Era slicer (gold border)
- [ ] Growth timeline area chart (blue border)
- [ ] Movies by era column chart (gold border)
- [ ] Decade growth line chart (red border)
- [ ] Era transitions ribbon chart (purple border)
- [ ] Historical insights text at bottom
- [ ] All visuals have proper borders
- [ ] Black background throughout

---

## ➡️ Next Steps

**Page 3 is done!** Ready to build the final page?

**Page 4: Quality & Discovery** will include:
- Quality score analysis
- Hidden gems identification
- Blockbuster tracking
- Rating distributions
- Discovery insights

**Save your work and let me know when you're ready for Page 4!** 🎬📊✨
