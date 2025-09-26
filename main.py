"""Amazon Sales Data Analysis"""

import os
import pandas as pd
import matplotlib.pyplot as plt


def load_data(filepath: str) -> pd.DataFrame:
    """
    Load the Amazon sales data from a CSV file and clean basic issues like
    missing values and inconsistent column names.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    # Read CSV
    df = pd.read_csv(filepath)

    # Clean column names (strip spaces)
    df.columns = df.columns.str.strip()

    # Drop empty columns
    df = df.dropna(axis=1, how="all")

    # Remove cancelled orders
    if "Status" in df.columns:
        df = df[~df["Status"].str.contains("Cancelled", na=False)]

    # Ensure numeric fields are clean
    if "Amount" in df.columns:
        df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    if "Qty" in df.columns:
        df["Qty"] = pd.to_numeric(df["Qty"], errors="coerce")

    # Parse Date into datetime
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce", dayfirst=False)

    return df


def revenue_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate total revenue per product category.
    """
    grouped = (
        df.groupby("Category")["Amount"]
        .sum()
        .reset_index()
        .sort_values(by="Amount", ascending=False)
    )
    return grouped


def monthly_sales_trend(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate monthly sales totals to identify growth/decline trends.
    """
    df["YearMonth"] = df["Date"].dt.to_period("M")
    trend = (
        df.groupby("YearMonth")["Amount"]
        .sum()
        .reset_index()
        .sort_values(by="YearMonth")
    )
    return trend


def plot_revenue_by_category(grouped: pd.DataFrame):
    """
    Plot a bar chart of revenue per category.
    """
    plt.figure(figsize=(10, 6))
    plt.bar(grouped["Category"], grouped["Amount"], color="skyblue")
    plt.title("Revenue by Product Category")
    plt.xlabel("Category")
    plt.ylabel("Total Revenue (INR)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def plot_monthly_sales_trend(trend: pd.DataFrame):
    """
    Plot a line chart of monthly sales trends.
    """
    plt.figure(figsize=(10, 6))
    plt.plot(trend["YearMonth"].astype(str), trend["Amount"], marker="o", linestyle="-")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Revenue (INR)")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def main():
    """Main function to execute analysis and plotting."""
    # Path to dataset
    filepath = "data/Amazon Sale Report.csv"

    # Load and clean data
    df = load_data(filepath)

    # --- Question 1: Which product categories generate the most revenue? ---
    category_revenue = revenue_by_category(df)
    print("Revenue by Category:")
    print(category_revenue.head())
    plot_revenue_by_category(category_revenue)

    # --- Question 2: What are the overall sales trends over time? ---
    monthly_trend = monthly_sales_trend(df)
    print("\nMonthly Sales Trend:")
    print(monthly_trend.head())
    plot_monthly_sales_trend(monthly_trend)


if __name__ == "__main__":
    main()
