# Retail Intelligence Dashboard

## Project Overview
The Retail Intelligence Dashboard is an interactive Business Intelligence application developed using Python and Streamlit.

The dashboard analyzes historical weekly sales data for a retail supermarket chain consisting of 45 stores and 81 departments. It helps understand sales trends, identify peak-demand periods, compare holiday and non-holiday performance, and evaluate the relationship between markdowns and sales.

## Business Problem
Retail businesses experience fluctuations in customer demand throughout the year. These fluctuations may lead to stock shortages, long queues during peak periods, and excess inventory or staffing during ordinary weeks.

This dashboard provides insights into historical sales patterns to support better operational planning and data-driven decision-making.

## Dataset
The project uses a retail sales database (`bidm.db`) containing:

- **Fact_Sales:** Weekly sales and related economic and markdown information.
- **Dim_Date:** Date, month, year, week, and holiday information.
- **Dim_Store:** Store identifiers, types, and sizes.
- **Dim_Department:** Department identifiers.

The dataset covers multiple stores and departments over several years.

## Key Performance Indicators (KPIs)

The dashboard includes the following KPIs:

1. **Total Weekly Sales per Store:** Total sales aggregated at the store-week level.
2. **Average Weekly Sales per Department:** Total department sales divided by the number of weeks.
3. **Holiday Uplift:** Percentage difference between average holiday-week sales and ordinary-week sales.
4. **Peak Weeks Sales Share:** Percentage of total sales generated during peak weeks.
5. **Peak Weeks Count:** Number of store-weeks where sales exceeded 1.5 times the store's average weekly sales.
6. **Markdown Effect:** Comparison of average sales during high-markdown and low-markdown weeks.
7. **Sales per Store Size:** Weekly store sales relative to store size.

## Dashboard Features

- Interactive date range filtering.
- Store type and individual store filtering.
- Department filtering.
- Holiday and non-holiday week filtering.
- Weekly sales trend visualization.
- Sales comparison across stores and store types.
- Top 10 departments by sales.
- Holiday versus non-holiday sales comparison.
- Peak-week analysis.
- Markdown effect analysis.
- Detailed store-week data table.
- CSV export for filtered sales data and store-week analysis.

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- SQLite

## How to Run the Project

1. Install the required libraries:

   ```bash
   pip install streamlit pandas plotly
   ```

2. Make sure `app.py` and `bidm.db` are in the correct project locations.

3. Open the project folder in the terminal.

4. Run the application:

   ```bash
   python -m streamlit run app.py
   ```

5. Open the local URL displayed in the terminal.

## Project Objective

The main objective is to transform historical retail sales data into meaningful business insights that help management understand demand patterns, monitor sales performance, and improve operational planning.