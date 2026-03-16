# Infotact Technical Internship Program
## Data Analytics Project 1: Omnichannel Retail Sales and Inventory Analytics Dashboard

This repository contains the deliverables for the four-week sprint outlining the Data Analytics pipeline and interactive Business Intelligence dashboard for Omnichannel Retail.

### Project Overview
The objective is to resolve systemic data fragmentation facing offline/online brick-and-mortar stores. This project standardizes transaction data, evaluates overall sales trends, identifies best-selling merchandise, uncovers peak operational purchasing behaviors, and empowers localized strategic insights for Supply Chain Managers and Retail Managers.

---

### Folder and File Structure
- `data/raw/` - Directory for initial, unstructured dataset logs containing discrepancies (`retail_sales_raw.csv`).
- `data/processed/` - Directory for structured, sanitized datasets ready for aggregation and visualization (`retail_sales_cleaned.csv`).
- `generate_data.py` - Synthetic data generation script to emulate the required raw retail transactions (with designed irregularities for testing).
- `week1_data_cleaning.py` - Python script representing Week 1's deliverable: handles null imputation, dedupes, time/date standardization, data-type validations.
- `week2_sql_queries.sql` - Core SQL syntax outlining table generation and answering Key Performance Indicators through aggregations (`GROUP BY`, `SUM`, `AVG`, `ORDER BY`).
- `week3_dashboard_guide.md` - Step-by-step documentation detailing Power BI integrations, architectural mapping, and visual formatting.
- `week4_final_report.md` - Complete Data Analytics Report presenting macro revenue indicators and summarizing strategic resolutions for Q4 performance improvements.

---

### Installation & Setup Instructions

#### 1. Data Processing Toolkit (Week 1)
Ensure standard Python data science libraries are installed:
```bash
pip install pandas numpy
```
Run the extraction pipeline:
```bash
python generate_data.py 
python week1_data_cleaning.py 
```
Output: High-fidelity `.csv` in `data/processed/`.

#### 2. Relational Database Interface (Week 2)
The database engine for this project is compatible with **PostgreSQL** or **MySQL**. 
- Launch your local Database IDE (e.g., pgAdmin or MySQL Workbench).
- Execute `week2_sql_queries.sql` to generate the primary schema and aggregate essential metrics (Peak hourly sales, ROI analysis, Geographical splits).

#### 3. Power BI Connectivity (Week 3)
- Ensure Microsoft Power BI Desktop is installed.
- Ingest `data/processed/retail_sales_cleaned.csv`.
- Construct interactive visualizations referencing `week3_dashboard_guide.md` guidelines.

#### 4. Analytics Strategy (Week 4)
Please view the compiled recommendations within `week4_final_report.md`.

---

### KPIs and Project Constraints Measured
- **Total Revenue**: Aggregate metric unifying all operations.
- **Top Product Categories**: Ranked sales to optimize dead stock control.
- **Peak Operational Timings**: Calculated operational purchasing spikes.
- **MoM / YoY Drill Defaults**: Filtering schemas enabled on the visualization client.

*Designed specifically for execution within the fast-paced Infotact ecosystem to establish enterprise-grade architecture patterns.*
