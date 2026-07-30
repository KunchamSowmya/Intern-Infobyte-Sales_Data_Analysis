from data_cleaning import load_data, clean_data
from visualization import (
    monthly_sales,
    top_products,
    region_sales,
    category_sales,
    state_sales,
    correlation_heatmap
)

# Load Dataset
df = load_data("data/sales_data.csv")

# Clean Dataset
df = clean_data(df)

# Basic Information
print("\nDataset Shape:", df.shape)

print("\nColumns:")
print(df.columns)

print("\nSummary:")
print(df.describe())

# Total Sales
print("\nTotal Sales:")
print(df['Sales'].sum())

# Visualizations
monthly_sales(df)
top_products(df)
region_sales(df)
category_sales(df),
state_sales(df),
correlation_heatmap(df)

print("\nProject Completed Successfully!")