# Project Design Phase - System Architecture & Design

## System Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                   DATA SOURCE LAYER                          │
│         food_ordering_behavior_dataset.csv (50,000 rows)    │
│                    (21 data fields)                          │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│               DATA PROCESSING LAYER                          │
│   ┌─────────────┬──────────────┬──────────────┐             │
│   │   Excel     │   SQL Query  │   Python     │             │
│   │             │              │   Analysis   │             │
│   └─────────────┴──────────────┴──────────────┘             │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              TABLEAU DATA SOURCE                             │
│              (Connected CSV File)                            │
└──────────────────────┬──────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
┌──────────────┐ ┌───────────────┐ ┌──────────────┐
│ Worksheets   │ │  Dashboard    │ │   Stories    │
│ (8 Charts)   │ │ (Consolidated)│ │ (Narrated)   │
└──────────────┘ └───────────────┘ └──────────────┘
```

## Data Flow Design

### Step 1: Data Source
- **Input**: CSV file with 50,000 records and 21 fields
- **Format**: Structured tabular data
- **Size**: Approximately 2-5 MB

### Step 2: Data Import into Tableau
- Connect CSV file directly to Tableau
- Automatic data type detection
- Data preview and validation
- Confirm successful import

### Step 3: Data Transformation
- Field categorization and grouping
- Calculated fields creation (Age Groups, Revenue metrics)
- Aggregations (Sum, Count, Average)
- Sorting and filtering parameters

### Step 4: Visualization Development
- Create individual worksheets for each chart
- Configure dimensions and measures
- Apply filters and parameters
- Format and style visualizations

### Step 5: Dashboard Assembly
- Combine multiple worksheets
- Add interactive filters
- Create drill-down capabilities
- Apply color coding and formatting

### Step 6: Story Creation
- Arrange visualizations in logical sequence
- Add narrative text and annotations
- Configure interactive elements
- Enable navigation between slides

## Visualization Design Specifications

### Chart 1: City vs Cuisine (Table)
```
Columns: City, Cuisine Type, Total Order Value
Type: Crosstab Table
Dimensions: City (Rows), Cuisine (Columns)
Measure: Sum of Order Value
Sort: Descending by Value
```

### Chart 2: Orders by Age Group & Restaurant Type (Stacked Bar)
```
X-Axis: Age Group
Y-Axis: Count of Orders
Stack: Restaurant Type
Color: Restaurant Type
Sort: Descending Count
```

### Chart 3: Cuisine Preference (Pie Chart)
```
Pie Slices: Cuisine Type
Size: Count of Orders
Color: Cuisine Type
Show Percentage: Yes
```

### Chart 4: Company Type & Meal Type Orders (Bar Chart)
```
X-Axis: Company Type
Y-Axis: Count of Orders
Filter: Meal Type = Dinner
Color: Meal Type
Legend: Yes
```

### Chart 5: Delivery Time Distribution (Histogram)
```
X-Axis: Delivery Time (Binned)
Y-Axis: Count of Orders
Bins: 10-minute intervals
Type: Bar Chart
Color: Light Blue
```

### Chart 6: Meal Type vs Customer Rating (Donut Chart)
```
Outer Ring: Meal Type
Inner Ring: Average Rating
Size: Count of Orders
Color: Meal Type
Show Legend: Yes
```

### Chart 7: Cities by Order Volume (Bar Chart)
```
X-Axis: City
Y-Axis: Count of Orders
Sort: Descending
Color: Blue gradient
Top N: 10 Cities (configurable)
```

### Chart 8: Revenue Contribution by Meal Type (Bar Chart)
```
X-Axis: Meal Type
Y-Axis: Sum of Order Value
Sort: Descending by Revenue
Color: Different color per meal type
Show Value Labels: Yes
```

## Dashboard Layout Design

### Dashboard Structure
```
┌────────────────────────────────────────────────────────────┐
│        FOOD ORDERING BEHAVIOR DASHBOARD                     │
├────────────────────────────────────────────────────────────┤
│ Filters: [City ▼] [Cuisine ▼] [Age Group ▼] [Meal Type ▼]  │
├────────────────────────────────────────────────────────────┤
│  ┌─────────────────────┐  ┌─────────────────────┐           │
│  │  City vs Cuisine    │  │  Orders by Age &    │           │
│  │      (Table)        │  │  Restaurant Type    │           │
│  │                     │  │   (Stacked Bar)     │           │
│  └─────────────────────┘  └─────────────────────┘           │
├────────────────────────────────────────────────────────────┤
│  ┌─────────────────────┐  ┌─────────────────────┐           │
│  │ Cuisine Preference  │  │ Company Type &      │           │
│  │   (Pie Chart)       │  │  Meal Type Orders   │           │
│  │                     │  │   (Bar Chart)       │           │
│  └─────────────────────┘  └─────────────────────┘           │
├────────────────────────────────────────────────────────────┤
│  ┌──────────────────────────────────────────┐              │
│  │  Delivery Time Distribution (Histogram)   │              │
│  └──────────────────────────────────────────┘              │
├────────────────────────────────────────────────────────────┤
│  ┌─────────────────────┐  ┌─────────────────────┐           │
│  │  Customer Rating    │  │ Cities by Order     │           │
│  │  (Donut Chart)      │  │  Volume (Bar)       │           │
│  └─────────────────────┘  └─────────────────────┘           │
├────────────────────────────────────────────────────────────┤
│  ┌──────────────────────────────────────────┐              │
│  │ Revenue Contribution by Meal Type (Bar)   │              │
│  └──────────────────────────────────────────┘              │
└────────────────────────────────────────────────────────────┘
```

## Story Flow Design

### Story Slide Sequence
1. **Slide 1: Cities by Order Volume** - Show market overview
2. **Slide 2: Cuisine Preference** - Display customer preferences
3. **Slide 3: Revenue by Meal Type** - Highlight revenue drivers
4. **Slide 4: Customer Ratings** - Show satisfaction metrics
5. **Slide 5: Summary & Insights** - Conclusions and recommendations

## Color Scheme Design
- **Primary Color**: #E84545 (Red/Orange - Brand accent)
- **Secondary Colors**: 
  - Light Gray: #F9F9F9 (Backgrounds)
  - Dark Gray: #212529 (Text)
  - Blue: #3A7BD5 (Charts)
  - Green: #27AE60 (Positive metrics)

## Interactivity Design

### Dashboard Filters
- **City Filter**: Dropdown with all cities
- **Cuisine Filter**: Multi-select list
- **Age Group Filter**: Slider or category selector
- **Meal Type Filter**: Checkbox group
- **Restaurant Type Filter**: Multi-select

### Drill-down Capabilities
- Click on city to see restaurant details
- Click on cuisine to see age group breakdown
- Hover for tooltips with detailed information
- Right-click for context menu options

## Performance Optimization Design
- Materialized views for common queries
- Efficient data binning for histograms
- Index on frequently filtered fields
- Cache popular dashboard views
- Lazy loading for large datasets

---
**Created**: July 10, 2026
**Version**: 1.0
**Design Status**: Approved for Implementation
