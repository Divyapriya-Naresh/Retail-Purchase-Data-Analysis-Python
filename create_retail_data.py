import pandas as pd
import numpy as np

np.random.seed(42)

data = {
    "Customer_ID": np.random.randint(1001, 1101, 200),
    "Product_Category": np.random.choice(
        ["Electronics", "Clothing", "Groceries", "Furniture", "Beauty"], 200
    ),
    "Purchase_Amount": np.random.randint(200, 10000, 200),
    "Purchase_Date": pd.date_range(
        start="2026-01-01", periods=200, freq="D"
    ),
    "Payment_Mode": np.random.choice(
        ["UPI", "Credit Card", "Debit Card", "Cash"], 200
    )
}

df = pd.DataFrame(data)

df.to_csv("retail_customers.csv", index=False)

print("Dataset created successfully!")
print(df.head())