# E-Commerce Orders, Sales & Returns Analysis

## Problem
Analyze a 500-order e-commerce dataset (`ecommerce_sales_sample.csv`) to understand category performance, profit margins, top cities, monthly sales trends, payment modes, and loss-making orders.

## Approach
- Loaded the dataset (`500` rows, `14` columns) using `pandas` and verified `0` missing values, `0` full duplicate rows, and `0` duplicate `Order_ID`s.
- Converted `Order_Date` to datetime, extracted `Order_Month`, and created `Profit_Margin` (`(Profit / Sales) * 100`).
- Aggregated data with `groupby()` and `agg()` across `Category`, `City`, `Order_Month`, and `Payment_Mode`, and checked rows with `Profit < 0`.

## Key Findings
- **Category Revenue vs. Margin:** `Electronics` leads in total sales (`14,376,000.0`) and total profit (`5,701,600.0`) with a `52.06%` average margin, while `Home & Kitchen` (`73.32%`) and `Accessories` (`70.07%`) have higher average profit margins despite lower sales volume.
- **Top Cities:** `Delhi` (`2,559,825.0`) and `Bengaluru` (`2,233,215.0`) lead city-level sales, followed by `Ahmedabad`, `Kolkata`, and `Chennai`.
- **Monthly Trend:** Sales peak in `October` (`2,213,275.0`), `August` (`1,985,070.0`), and `September` (`1,790,690.0`), with `April` (`922,450.0`) being the lowest.
- **Payment Modes & Losses:** `Credit Card` (`4,182,720.0`) and `Net Banking` (`3,823,400.0`) lead payment-mode sales alongside `Cash on Delivery` (`3,461,455.0`), and `0` loss-making orders (`Profit < 0`) appeared in this sample.