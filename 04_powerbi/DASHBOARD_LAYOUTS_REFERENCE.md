# 🎬 BoxOffice CARTEL - Dashboard Layout Reference

## Quick Visual Guide for All 4 Pages

This document provides a bird's-eye view of all dashboard layouts for quick reference.

---

## Page 1: Executive Overview

**Purpose:** High-level snapshot with key metrics  
**Visuals:** 7 + 2 slicers  
**Canvas:** 1920 x 1080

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

### Key Elements:
- **Top Row:** 4 KPI cards + 2 slicers (Era, Region)
- **Middle Row:** Treemap (left), Timeline chart (center), Donut (right)
- **Bottom Row:** Top 10 Languages bar chart
- **Footer:** Key insights text

---

## Page 2: Regional Industries

**Purpose:** Language-specific deep dive  
**Visuals:** 6 + 2 slicers + 3 buttons  
**Canvas:** 1920 x 1080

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

### Key Elements:
- **Top Row:** Language slicer (multi-select), Decade slicer, 4 KPI cards, Bookmark buttons
- **Middle Row:** Performance matrix (left), Industry comparison chart (right)
- **Bottom Row:** Genre distribution stacked bar chart
- **Feature:** Bookmark navigation for quick industry comparisons

---

## Page 3: Time Intelligence

**Purpose:** Historical trends and evolution  
**Visuals:** 8 + 1 timeline slicer  
**Canvas:** 1920 x 1080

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

### Key Elements:
- **Top Row:** Timeline range slicer (1913-2024)
- **Middle Row:** Large combo chart (volume + quality), 4 era cards
- **Bottom Row:** Decade heatmap, Era statistics table, Growth indicators
- **Feature:** Interactive timeline for any date range selection

---

## Page 4: Quality & Discovery

**Purpose:** Excellence analysis and movie discovery  
**Visuals:** 8 + 3 slicers  
**Canvas:** 1920 x 1080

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

### Key Elements:
- **Top Row:** Search box, Rating slicer, Popularity slicer
- **Middle Row:** Scatter plot (rating vs popularity), Top 20 table
- **Card Row:** Quality mix, Blockbusters, Excellence by genre, Popularity donut
- **Bottom Row:** Hidden gems table, Quality score gauge, Reserved space
- **Feature:** Movie search and multi-dimensional filtering

---

## Design Specifications Summary

### Color Palette
```
Background:  #0a0a0a (Theater Black)
Primary:     #FFD700 (Gold)
Secondary:   #DC143C (Cinema Red)
Accent:      #4169E1 (Royal Blue)
Text:        #FFFFFF (White)
Subtle:      #808080 (Gray)
```

### Typography
- **Headers:** Segoe UI Bold, 36pt (page title), 16pt (visual titles)
- **Body:** Segoe UI, 10-12pt
- **KPIs:** Segoe UI Bold, 48pt

### Visual Counts
| Page | Visuals | Slicers | Buttons | Total |
|------|---------|---------|---------|-------|
| 1    | 7       | 2       | 0       | 9     |
| 2    | 6       | 2       | 3       | 11    |
| 3    | 8       | 1       | 0       | 9     |
| 4    | 8       | 3       | 0       | 11    |
| **Total** | **29** | **8** | **3** | **40** |

---

## Navigation Flow

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Page 1    │────▶│   Page 2    │────▶│   Page 3    │────▶│   Page 4    │
│  Overview   │     │  Regional   │     │  Timeline   │     │  Quality    │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
      │                    │                    │                    │
      └────────────────────┴────────────────────┴────────────────────┘
                    Navigation Buttons (Top Right)
```

---

## Interactivity Map

### Cross-Filtering
- **Page 1:** All visuals cross-filter each other
- **Page 2:** Matrix ↔ Charts, Slicers → All
- **Page 3:** Timeline → All, Cards → Charts
- **Page 4:** Scatter ↔ Table, Slicers → All

### Synchronized Slicers
- Era slicer (Page 1) → Synced to all pages
- Language Category (Page 1) → Synced to all pages

### Bookmarks
- **Page 2:** Bollywood Focus, Tollywood Focus, Kollywood Focus

---

## Build Order Recommendation

1. **Start:** Page 1 (Foundation)
2. **Next:** Page 4 (Uses similar visuals)
3. **Then:** Page 2 (More complex interactions)
4. **Finally:** Page 3 (Timeline features)

---

## Quick Reference: Visual Positions

### Page 1
- KPI Cards: Y=140, Height=140
- Main Visuals: Y=300, Height=400
- Bar Chart: Y=720, Height=80

### Page 2
- Slicers: Y=140, Height=200
- Matrix: Y=360, Height=440
- Charts: Y=360, Height=440

### Page 3
- Timeline: Y=140, Height=100
- Combo Chart: Y=260, Height=440
- Bottom Row: Y=720, Height=300

### Page 4
- Search/Filters: Y=140, Height=80
- Scatter/Table: Y=240, Height=480
- Cards: Y=740, Height=280

---

**Use this reference while building to ensure consistent layout across all pages!** 🎨📐
