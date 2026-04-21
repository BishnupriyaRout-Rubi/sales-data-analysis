import pandas as pd
import matplotlib.pyplot as plt
import os

# Check current folder
print("Current Working Directory:", os.getcwd())

# Load data
data = pd.read_csv("sales_data.csv")

# Convert Date column to datetime
data["Date"] = pd.to_datetime(data["Date"])

# Create new column: Revenue
data["Revenue"] = data["Price"] * data["Quantity"]

# ==============================
# 1. Total Revenue
# ==============================
total_revenue = data["Revenue"].sum()
print("Total Revenue:", total_revenue)

# ==============================
# 2. Top Selling Products
# ==============================
top_products = data.groupby("Product")["Quantity"].sum().sort_values(ascending=False)

print("\nTop Selling Products:\n")
print(top_products)

# ==============================
# 3. Category-wise Revenue
# ==============================
category_revenue = data.groupby("Category")["Revenue"].sum()

print("\nCategory-wise Revenue:\n")
print(category_revenue)

# ==============================
# 4. Monthly Sales Trend
# ==============================
monthly_sales = data.groupby(data["Date"].dt.month)["Revenue"].sum()

print("\nMonthly Sales:\n")
print(monthly_sales)

# ==============================
# 5. SAVE GRAPH 1
# ==============================
plt.figure()
top_products.plot(kind='bar')

plt.title("Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity")

plt.savefig("top_products.png")
plt.close()

# ==============================
# 6. SAVE GRAPH 2
# ==============================
plt.figure()
monthly_sales.plot(kind='line', marker='o')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.savefig("monthly_sales.png")
plt.close()

print("\n✅ Graphs saved successfully!")