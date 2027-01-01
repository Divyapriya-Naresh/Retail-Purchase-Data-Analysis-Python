import pandas as pd

df = pd.read_csv("retail_customers.csv")

print(df.head())
print(df.shape)
print(df.info())

df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"])

print(df.info())

print(df.isnull().sum())

print(df.duplicated().sum())

print(df.describe())

customer_frequency = df["Customer_ID"].value_counts()

print(customer_frequency.head(10))

category_sales = df.groupby("Product_Category")["Purchase_Amount"].sum()

print(category_sales.sort_values(ascending=False))

avg_category_spending = df.groupby("Product_Category")["Purchase_Amount"].mean()

print(avg_category_spending.sort_values(ascending=False).round(2))

#payment mode analysis
payment_analysis = df.groupby("Payment_Mode")["Purchase_Amount"].sum()

print(payment_analysis.sort_values(ascending=False))

#Monthly sales trend

df["Month"] = df["Purchase_Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Purchase_Amount"].sum()

print(monthly_sales)

#weekday vs weekend sales analysis

df["Day"] = df["Purchase_Date"].dt.day_name()

df["Day_Type"] = df["Day"].apply(
    lambda x: "Weekend" if x in ["Saturday", "Sunday"] else "Weekday"
)

day_sales = df.groupby("Day_Type")["Purchase_Amount"].sum()

print(day_sales)

#customer spending analysis

customer_spending = df.groupby("Customer_ID")["Purchase_Amount"].sum()

print(customer_spending.sort_values(ascending=False).head(10))

#High-value and low-value customer segmentation

customer_spending = customer_spending.reset_index()

customer_spending["Customer_Type"] = customer_spending["Purchase_Amount"].apply(
    lambda x: "High Value" if x >= 20000 else "Low Value"
)

print(customer_spending["Customer_Type"].value_counts())

#Visualize category-wise sales (Chart)

import matplotlib.pyplot as plt

category_sales.sort_values().plot(kind="barh")

plt.title("Sales by Product Category")
plt.xlabel("Total Sales")
plt.ylabel("Product Category")
plt.tight_layout()
plt.show()

#Monthly sales trend chart

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#Paymen mode sales chart

payment_analysis.sort_values().plot(kind="bar", color="skyblue")

plt.title("Sales by Payment Mode")
plt.xlabel("Payment Mode")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#Weekday vs Weekend Sales Chart

day_sales.plot(kind="bar", color="orange")

plt.title("Weekday vs Weekend Sales")
plt.xlabel("Day Type")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

#Analysis

customer_spending.to_csv("customer_spending_analysis.csv", index=False)
category_sales.to_csv("category_sales_analysis.csv")
monthly_sales.to_csv("monthly_sales_analysis.csv")

print("Analysis files saved successfully!")

print("\nRETAIL CUSTOMER PURCHASE ANALYSIS")
print("---------------------------------")

print("Total Transactions:", len(df))
print("Unique Customers:", df["Customer_ID"].nunique())
print("Total Sales:", df["Purchase_Amount"].sum())
print("Average Purchase:", round(df["Purchase_Amount"].mean(), 2))

print("Top Product Category:", category_sales.idxmax())
print("Top Payment Mode:", payment_analysis.idxmax())
print("Highest Sales Month:", monthly_sales.idxmax())

print("\nProject Completed Successfully!")
