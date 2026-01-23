# 🏠 Real Estate Sales Analysis (Python)

## Project Overview

This project presents an **exploratory data analysis (EDA)** of a real-world real estate sales dataset sourced from Kaggle. Using Python, the analysis examines **sales trends over time** and **pricing variation across neighborhoods**, with a focus on extracting interpretable insights through aggregation and visualisation.

The project demonstrates how a data analyst approaches real estate data: cleaning and transforming raw records, engineering meaningful metrics, and communicating trends using clear, business-relevant charts.

---

## Data Source

- Real estate sales dataset from Kaggle
- Includes attributes such as:
  - Sale date
  - Sale price
  - Finished area
  - Neighborhood identifier

---

## Analytical Approach

The analysis focuses on three core questions commonly relevant in real estate and market analysis:

### 1. How do total real estate sales vary over time?
- Converted sale dates into quarterly and monthly time periods
- Aggregated total sale value by quarter
- Visualised overall market activity trends using bar charts

### 2. How does pricing differ across neighborhoods?
- Engineered a **price-per-area** metric to normalise prices
- Filtered invalid or extreme values to improve data quality
- Identified **top and bottom neighborhoods** by average price per unit area
- Used horizontal bar charts to clearly compare locations

### 3. Are there seasonal patterns in real estate sales?
- Aggregated sales by month and year
- Visualised seasonality using a **stacked bar chart**
- Highlighted the month with the highest overall sales volume across years

---

## Visualisations

The project includes:
- Quarterly total sales bar charts
- Neighborhood-level price-per-area comparisons (top & bottom segments)
- Monthly stacked sales trends across multiple years

Each visualisation is preceded by a brief description to clearly communicate its analytical purpose.

---

## Tools & Technologies

- **Python**
- **pandas** for data manipulation
- **matplotlib** and **seaborn** for visualisation
- Jupyter Notebook

---

## Why This Project Matters

This analysis highlights some of my key core data analyst skills:
- Time-series aggregation and trend analysis  
- Metric engineering (e.g. price per area)  
- Segmentation and comparative analysis  
- Data cleaning and filtering for analytical accuracy  
- Translating raw transaction data into interpretable insights  
