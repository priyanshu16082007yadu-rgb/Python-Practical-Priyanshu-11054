import pandas as pd
import numpy as np

# Step 1: Create Sales DataFrame (15 records)

data = {
    "Order_ID": range(101, 116),

    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10", "2026-01-11", "2026-01-12",
        "2026-01-13", "2026-01-14", "2026-01-15"
    ],

    "Region": [
        "North", "South", "East", "West", "North",
        "South", np.nan, "West", "East", "North",
        "South", "East", "West", "North", "South"
    ],

    "Category": [
        "Electronics", "Clothing", "Furniture", "Electronics",
        "Clothing", "Furniture", "Electronics", np.nan,
        "Clothing", "Furniture", "Electronics", "Clothing",
        "Furniture", "Electronics", "Clothing"
    ],

    "Product": [
        "Laptop", "Shirt", "Table", "Mobile", "Jeans",
        "Chair", "Headphones", "Shoes", "Jacket",
        "Sofa", "Tablet", "T-Shirt", np.nan,
        "Keyboard", "Shoes"
    ],

    "Units_Sold": [
        5, 10, 3, 8, np.nan,
        6, 12, 7, 4, 2, 9, 15, 5, 11, 8
    ],

    "Unit_Price": [
        50000, 800, 5000, np.nan, 1200,
        3000, 1500, 2000, 2500, 15000,
        20000, 600, 4000, 1000, 1800
    ]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)


# Step 2: Add 2 duplicate rows

duplicates = df.iloc[[2, 7]]

df = pd.concat([df, duplicates], ignore_index=True)

print("\nDataFrame With Duplicates:")
print(df)


# Step 3: Remove duplicate records

df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

print("Total Records:", len(df))


# Step 4: Handle Missing Values

# Fill numeric columns using median

df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill categorical columns using mode

columns = ["Region", "Category", "Product"]

for col in columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# Fill missing Date using mode

df["Date"] = df["Date"].fillna(df["Date"].mode()[0])

# Convert Date into datetime format

df["Date"] = pd.to_datetime(df["Date"])

print("\nAfter Handling Missing Values:")
print(df)


# Step 5: Calculate Total Sales using Series Arithmetic

units = df["Units_Sold"]
price = df["Unit_Price"]

# Pandas aligns Series using their index

df["Total_Sales"] = units * price

print("\nTotal Sales:")
print(df[["Order_ID", "Units_Sold", "Unit_Price", "Total_Sales"]])


# Step 6: Filtering using loc

print("\nNorth Region Sales:")

north_sales = df.loc[df["Region"] == "North"]

print(north_sales)


# Filter sales greater than 10000

print("\nSales Greater Than 10000:")

high_sales = df.loc[
    df["Total_Sales"] > 10000,
    ["Order_ID", "Product", "Total_Sales"]
]

print(high_sales)


# Step 7: Indexing using iloc

print("\nFirst 5 Records:")

print(df.iloc[0:5])


# Step 8: GroupBy Region

print("\nRegion Wise Sales Summary:")

region_summary = df.groupby("Region").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Total_Orders=("Order_ID", "count"),
    Total_Revenue=("Total_Sales", "sum")
)

print(region_summary)


# Step 9: GroupBy Category

print("\nCategory Wise Sales Summary:")

category_summary = df.groupby("Category").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Total_Orders=("Order_ID", "count"),
    Total_Revenue=("Total_Sales", "sum")
)

print(category_summary)


# Step 10: Describe Function

print("\nStatistical Description:")

print(df.describe())


# Step 11: Final Summary

print("\n========== FINAL SALES REPORT ==========")

print("Total Transactions:", len(df))

print("Total Units Sold:", df["Units_Sold"].sum())

print("Total Revenue:", df["Total_Sales"].sum())

print("Average Sales:", df["Total_Sales"].mean())

print("\nSales Analysis Completed Successfully!")