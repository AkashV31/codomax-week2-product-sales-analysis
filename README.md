# Product Sales Analysis

> **Codomax Internship — Week 2 Task**

A Python script that cleans, transforms, filters, aggregates, and visualizes product sales data using **NumPy**, **Pandas**, and **Matplotlib**. It removes duplicate orders, imputes missing unit counts, flags high-value orders, performs conditional/text filtering and groupby aggregations, and exports both a cleaned CSV and a 2-panel chart.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.x-013243?logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-3.x-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557C)
![Internship](https://img.shields.io/badge/Codomax-Week%202%20Task-4F46E5)

---

## Output Chart

![Product Sales Charts](week2_charts.png)

---

## Program Output

```text
First 5 rows:
   Order_ID         Product     Category Region  Units  Price
0       101      Laptop Pro  Electronics  North    4.0    800
1       102    Cotton Shirt     Clothing  South   10.0     40
2       103  Wireless Mouse  Electronics   East    8.0     25
3       104     Python Book        Books   West   12.0     35
4       105    Denim Jacket     Clothing  North    NaN     70

Quick stats:
         Order_ID      Units        Price
count   13.000000  11.000000    13.000000
mean   106.230769   7.909091   213.846154
std      3.585941   3.534248   363.422125
min    101.000000   3.000000    25.000000
25%    103.000000   5.500000    35.000000
50%    106.000000   8.000000    50.000000
75%    109.000000   9.500000   120.000000
max    112.000000  15.000000  1200.000000

Duplicate rows found: 1

Missing values:
Order_ID    0
Product     0
Category    0
Region      0
Units       2
Price       0
dtype: int64

Electronics sold in North region:
       Product  Units  Total_Sales
0   Laptop Pro    4.0       3200.0
8  Smart Watch    5.0       1250.0

Orders containing 'Laptop':
    Order_ID        Product  Total_Sales
0        101     Laptop Pro       3200.0
5        106  Gaming Laptop       3600.0
10       111   Laptop Stand        400.0

Top 5 Orders:
    Order_ID            Product     Category  Total_Sales
5        106      Gaming Laptop  Electronics       3600.0
0        101         Laptop Pro  Electronics       3200.0
8        109        Smart Watch  Electronics       1250.0
11       112  Bluetooth Speaker  Electronics        840.0
4        105       Denim Jacket     Clothing        560.0

Total Sales by Category:
Category
Electronics    9490.0
Clothing       1500.0
Books          1275.0
Name: Total_Sales, dtype: float64

Average Sales by Region:
Region
East      335.00
North    1670.00
South    1483.33
West      600.00
Name: Total_Sales, dtype: float64

--- Summary ---
Total Cleaned Orders: 12
Total Revenue: 12265.0
Average Order Value: 1022.08
Top Category: Electronics
Top Region (by avg sales): North
Price vs Total Sales Correlation: 0.98
```

---

## Summary Findings

| Metric | Value |
| :--- | :--- |
| **Raw / Cleaned Orders** | 13 → **12** (1 duplicate removed) |
| **Missing Values Fixed** | 2 missing `Units` filled with rounded mean (`8`) |
| **Total Revenue** | **12,265.0** |
| **Average Order Value** | **1,022.08** |
| **Top Category** | Electronics (**9,490.0**) |
| **Top Region (by Avg Sales)** | North (**1,670.00**) |
| **Price vs. Total Sales Correlation** | **0.98** |

---

## Files

```text
codomax-week2-product-sales-analysis/
├── product_sales_analysis.py   # Main analysis script
├── product_sales.csv           # Sample raw input data
├── product_sales_cleaned.csv   # Cleaned & enriched output table
├── week2_charts.png            # Generated Matplotlib chart (2 subplots)
├── requirements.txt            # Python dependencies
├── .gitignore
└── README.md
```

---

## How to Run

```bash
git clone https://github.com/AkashV31/codomax-week2-product-sales-analysis.git
cd codomax-week2-product-sales-analysis
pip install -r requirements.txt
python product_sales_analysis.py
```

---

## Author

**Akash Vishwakarma** ([@AkashV31](https://github.com/AkashV31))  
**Codomax Internship — Week 2 Task**
