import pandas as pd

df = pd.read_csv("ecommerce_sales_sample.csv")

print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nMissing values:\n", df.isnull().sum())


# Kitni poori duplicate rows hain
print("Full duplicate rows:", df.duplicated().sum())

# Agar koi mile toh unhe dekhne ke liye
print(df[df.duplicated(keep=False)])

# Kitne duplicate Order_IDs hain
print("Duplicate Order_IDs:", df["Order_ID"].duplicated().sum())

# Un rows ko dekhna jinka Order_ID repeat ho raha hai
print(df[df["Order_ID"].duplicated(keep=False)].sort_values("Order_ID"))


df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Profit_Margin"] = (df["Profit"] / df["Sales"]) * 100

cat_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print("Category-wise Sales:\n", cat_sales)


# 1. Payment Mode ke hisaab se total Sales (zyada se kam)
payment_sales = df.groupby("Payment_Mode")["Sales"].sum().sort_values(ascending=False)
print("\nPayment Mode-wise Sales:\n", payment_sales)

# 2. Kitne orders mein loss hua (Profit < 0)
loss_orders = df[df["Profit"] < 0]
print("\nLoss-making orders count:", loss_orders.shape[0])

# 4. Monthly column (agar upar nahi banaya tha toh yahan safely ban jayega)
df["Order_Month"] = df["Order_Date"].dt.month_name()

# 5. Category-wise Sales, Profit & Average Profit Margin
cat_summary = (
    df.groupby("Category")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Avg_Profit_Margin=("Profit_Margin", "mean"),
    )
    .sort_values(by="Total_Sales", ascending=False)
    .round(2)
)
print("\nCategory-wise Summary:\n", cat_summary)

# 6. Top 5 Cities by Sales
top_cities = (
    df.groupby("City")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
    .round(2)
)
print("\nTop 5 Cities by Sales:\n", top_cities)

# 7. Monthly Sales Trend
monthly_sales = (
    df.groupby("Order_Month")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .round(2)
)
print("\nMonthly Sales Trend:\n", monthly_sales)