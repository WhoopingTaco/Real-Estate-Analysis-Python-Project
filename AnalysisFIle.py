import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tabulate import tabulate


df = pd.read_csv("/content/real-estate-sales-dataset.csv")

# 1. Total Sale per Quarter (Vertical Bar Chart)
df["SaleDate"] = pd.to_datetime(df["SaleDate"])
df["Quarter"] = df["SaleDate"].dt.to_period("Q")
total_sales_per_quarter = df.groupby("Quarter")["SalePrice"].sum().reset_index()

plt.figure(figsize=(8,5))
plt.bar(total_sales_per_quarter["Quarter"].astype(str),
        total_sales_per_quarter["SalePrice"])

plt.title("Total Real Estate Sales per Quarter")
plt.xlabel("Quarter")
plt.ylabel("Total Sale Price")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2. Average Sale Price per Area (Horizontal Bar Chart)
df_area = df[df["TotalFinishedArea"] > 0].copy()
df_area["PricePerArea"] = df_area["SalePrice"] / df_area["TotalFinishedArea"]

avg_sale_per_neighborhood = ( df_area.groupby("xrPrimaryNeighborhoodID")["PricePerArea"].mean().reset_index()
)

# Top 10 neighborhoods by average price per area
top10_neighborhoods = avg_sale_per_neighborhood.nlargest(10, "PricePerArea")
plt.figure(figsize=(8,6))
plt.barh(top10_neighborhoods["xrPrimaryNeighborhoodID"].astype(str),
         top10_neighborhoods["PricePerArea"])
plt.title("Average Sale Price per Area by Neighborhood (Top 10)")
plt.xlabel("Average Price per Area ($/sqft)")
plt.ylabel("Neighborhood ID")
plt.tight_layout()
plt.show()

df_area = df[(df["TotalFinishedArea"] > 0) &
             (df["SalePrice"] > 0)]
df_area["PricePerArea"] = df_area["SalePrice"] / df_area["TotalFinishedArea"]
df_area = df_area[df_area["PricePerArea"] > 1]
avg_sale_per_neighborhood = (df_area.groupby("xrPrimaryNeighborhoodID")["PricePerArea"].mean().reset_index())

# Bottom 10 neighborhoods by average price per area
bottom10_neighborhoods = avg_sale_per_neighborhood.nsmallest(10, "PricePerArea")
plt.figure(figsize=(8,6))
plt.barh(bottom10_neighborhoods["xrPrimaryNeighborhoodID"].astype(str),
         bottom10_neighborhoods["PricePerArea"])
plt.title("Average Sale Price per Area by Neighborhood (Bottom 10)")
plt.xlabel("Average Price per Area ($/sqft)")
plt.ylabel("Neighborhood ID")
plt.tight_layout()
plt.show()

# Extract Year & Month
df["Year"] = df["SaleDate"].dt.year
df["Month"] = df["SaleDate"].dt.month

# Group sales by Year & Month
sales_per_month_year = df.groupby(["Year", "Month"])["SalePrice"].sum().unstack(fill_value=0)

# Transpose for plotting (Months on x-axis)
sales_per_month_year_T = sales_per_month_year.T

# Plot stacked bar chart
ax = sales_per_month_year_T.plot(
    kind="bar", stacked=True, figsize=(12,6), width=0.8,
    cmap="tab20"   # nice color palette
)

# Titles & labels
plt.title("Total Real Estate Sales per Month (Stacked by Year)", fontsize=16, weight="bold")
plt.xlabel("Month")
plt.ylabel("Total Sale Price")
plt.xticks(range(12),
           ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],
           rotation=0)

# Legend
plt.legend(title="Year", bbox_to_anchor=(1.02, 1), loc="upper left")

# Find the biggest sale month across all years
month_totals = sales_per_month_year_T.sum(axis=1)
max_month = month_totals.idxmax()
max_value = month_totals.max()

ax.annotate(f"Highest: {max_value:,.0f}",
            xy=(max_month-1, max_value),
            xytext=(max_month-1, max_value*1.05),
            ha="center", color="red", fontsize=12, weight="bold",
            arrowprops=dict(facecolor="red", shrink=0.05))

plt.tight_layout()
plt.show()

