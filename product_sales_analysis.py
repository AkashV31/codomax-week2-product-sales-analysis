import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Create a sample dataset and save as CSV
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 103],
    "Product": ["Laptop Pro", "Cotton Shirt", "Wireless Mouse", "Python Book",
                "Denim Jacket", "Gaming Laptop", "Data Book", "Running Shoes",
                "Smart Watch", "SQL Guide", "Laptop Stand", "Bluetooth Speaker", "Wireless Mouse"],
    "Category": ["Electronics", "Clothing", "Electronics", "Books",
                 "Clothing", "Electronics", "Books", "Clothing",
                 "Electronics", "Books", "Electronics", "Electronics", "Electronics"],
    "Region": ["North", "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East", "West", "East"],
    "Units": [4, 10, 8, 12, np.nan, 3, 9, 6, 5, 15, np.nan, 7, 8],
    "Price": [800, 40, 25, 35, 70, 1200, 45, 90, 250, 30, 50, 120, 25]
}

pd.DataFrame(data).to_csv("product_sales.csv", index=False)

# 2. Load and inspect the CSV
df = pd.read_csv("product_sales.csv")
print("First 5 rows:")
print(df.head())

print("\nQuick stats:")
print(df.describe())

# 3. Clean data: remove duplicates and fill missing values
print("\nDuplicate rows found:", df.duplicated().sum())
df = df.drop_duplicates()

print("\nMissing values:")
print(df.isnull().sum())

df["Units"] = df["Units"].fillna(round(df["Units"].mean()))

# 4. Add a calculated column (Total Sales)
df["Total_Sales"] = df["Units"] * df["Price"]

# Conditional change using loc (flag big orders)
df["Order_Size"] = "Regular"
df.loc[df["Total_Sales"] >= 1000, "Order_Size"] = "High Value"

# 5. Filtering and sorting
# Filter using multiple conditions
north_electronics = df.loc[(df["Region"] == "North") & (df["Category"] == "Electronics")]
print("\nElectronics sold in North region:")
print(north_electronics[["Product", "Units", "Total_Sales"]])

# Filter using text search (products containing 'Laptop')
laptop_orders = df.loc[df["Product"].str.contains("Laptop")]
print("\nOrders containing 'Laptop':")
print(laptop_orders[["Order_ID", "Product", "Total_Sales"]])

# Sort by Total_Sales (highest first)
top_orders = df.sort_values("Total_Sales", ascending=False)
print("\nTop 5 Orders:")
print(top_orders[["Order_ID", "Product", "Category", "Total_Sales"]].head())

# 6. Groupby and aggregation
cat_summary = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False)
reg_avg = df.groupby("Region")["Total_Sales"].mean().round(2)

print("\nTotal Sales by Category:")
print(cat_summary)

print("\nAverage Sales by Region:")
print(reg_avg)

# 7. Relationship between variables
corr = df["Price"].corr(df["Total_Sales"])

# 8. Data Analysis Summary
print("\n--- Summary ---")
print("Total Cleaned Orders:", len(df))
print("Total Revenue:", np.sum(df["Total_Sales"]))
print("Average Order Value:", round(np.mean(df["Total_Sales"]), 2))
print("Top Category:", cat_summary.idxmax())
print("Top Region (by avg sales):", reg_avg.idxmax())
print("Price vs Total Sales Correlation:", round(corr, 2))

# Save modified CSV (without index)
df.to_csv("product_sales_cleaned.csv", index=False)

# 9. Basic Charts
plt.figure(figsize=(11, 4))

# Bar chart: Sales by Category
plt.subplot(1, 2, 1)
plt.bar(cat_summary.index, cat_summary.values, color="steelblue")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

# Scatter plot: Price vs Total Sales
plt.subplot(1, 2, 2)
plt.scatter(df["Price"], df["Total_Sales"], color="coral")
plt.title("Price vs Total Sales")
plt.xlabel("Price")
plt.ylabel("Total Sales")

plt.tight_layout()
plt.savefig("week2_charts.png")
plt.show()
