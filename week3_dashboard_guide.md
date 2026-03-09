# Project 1: Omnichannel Retail Sales and Inventory Analytics Dashboard

## Week 3: Dashboard Architecture and Data Visualization (Power BI Guide)

This guide provides step-by-step instructions to create the Interactive Power BI Dashboard, effectively visualizing the cleaned data to answer the core business questions.

### 1. Data Connection and Import
1. Open **Microsoft Power BI Desktop**.
2. Click on **Get Data**. As we've processed the flat file, select **Text/CSV**.
3. Navigate to and select `data/processed/retail_sales_cleaned.csv`.
4. Click **Load**. (Alternatively, if you chose to import this to a SQL database in Week 2, select **PostgreSQL/MySQL database** and connect using your local credentials).
5. Open the **Data** view on the left pane to verify the dataset features (`total_sales`, `day_of_week`, `hour_of_day`, `product`, `store_location`, `sales_channel`).

### 2. Dashboard Architecture Implementation

#### A. Overall Sales Trend Over a 12-Month Period
1. Navigate to the **Report** view.
2. Under Visualizations, select the **Line Chart**.
3. **Axis (X-axis):** Drag the `date_time` column here. Ensure the date hierarchy focuses on **Year** and **Month**.
4. **Values (Y-axis):** Drag `total_sales`.
5. **Formatting:** Title the chart "YoY and MoM Revenue Trends". Add data labels and slightly smoothen the line curve for aesthetics.

#### B. Revenue Contributions Categorized by Product Lines
1. Add a **Clustered Bar Chart** to the canvas.
2. **Axis (Y-axis):** Drag the `product` column.
3. **Values (X-axis):** Drag `total_sales`.
4. **Tooltips:** Drag the `quantity` column into the tooltips to quickly view units sold upon hovering.
5. **Formatting:** Title "Revenue by Product Category". This visualization helps inventory planners identify best-sellers vs. dead stock.

#### C. Order Volume / Revenue by Geographic Location
1. Use a **Map visual** or a **Donut Chart** (if analyzing fewer cities). Let's use a Donut Chart.
2. **Legend:** Drag the `store_location` column.
3. **Values:** Drag `total_sales`.
4. **Formatting:** Add percentages to the data labels to instantly showcase regional performance. Title it "Geographic Sales Distribution".

#### D. Time-Series Analysis: Peak Operational Hours
1. Select the **Matrix** or a **Heatmap** custom visual. Alternatively, a basic **Column Chart** works wonderfully.
2. Select **Clustered Column Chart**.
3. **Axis (X-axis):** Drag the `hour_of_day` column. (Ensure it's sorted numerically, 0-23).
4. **Values (Y-axis):** Drag `total_sales`.
5. **Formatting:** Turn on Data Colors to highlight the peak bars (e.g., 12:00 PM and 6:00 PM). Title "Peak Hourly Revenue". Give Store Managers actionable data for shift staffing.

#### E. Omnichannel Comparison (Online vs. Offline)
1. Add a **Card Visual** or **Pie Chart**.
2. **Legend (if Pie):** `sales_channel`.
3. **Values:** `total_sales`.
4. Title it "Omnichannel Split".

### 3. Slicers and Interactivity
To make the dashboard interactive for Regional Sales Directors and Store Managers:
1. Add a **Slicer** for `store_location`. This allows managers to drill down into specific regional nodes.
2. Add a **Slicer** for `sales_channel`. This helps compare digital models against physical POS systems.
3. Add a **Date Slicer** connected to the `date_time` column, enabling customizable timeframe filtering.

### 4. Enterprise-Grade Formatting
- Ensure a consistent color palette (e.g., brand colors or a sleek Dark Mode).
- Standardize all font families and sizes across visual titles.
- Implement clear borders or soft shadows around each visual for distinction.
- The dashboard should answer: Total Sales, Average Order Value, and present drill-down capabilities effortlessly. 
