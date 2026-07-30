import matplotlib.pyplot as plt
import seaborn as sns


# Monthly Sales Trend
def monthly_sales(df):

    df['Month'] = df['Order Date'].dt.month

    sales = df.groupby('Month')['Sales'].sum()

    plt.figure(figsize=(10, 5))
    sales.plot(marker='o')
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.grid(True)
    plt.tight_layout()

    plt.savefig("monthly_sales.png")
    plt.show()


# Top 10 Products
def top_products(df):

    products = (
        df.groupby('Product Name')['Sales']
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(12, 6))
    products.plot(kind='bar')

    plt.title("Top 10 Products by Sales")
    plt.xlabel("Product Name")
    plt.ylabel("Sales")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

    plt.savefig("top_products.png")
    plt.show()


# Region-wise Sales
def region_sales(df):

    region = df.groupby('Region')['Sales'].sum()

    plt.figure(figsize=(8, 8))
    region.plot(
        kind='pie',
        autopct='%1.1f%%'
    )

    plt.title("Region Wise Sales")
    plt.ylabel("")

    plt.savefig("region_sales.png")
    plt.show()


# Category-wise Sales
def category_sales(df):

    category = df.groupby('Category')['Sales'].sum()

    plt.figure(figsize=(8, 5))
    category.plot(kind='bar')

    plt.title("Category Wise Sales")
    plt.xlabel("Category")
    plt.ylabel("Sales")
    plt.tight_layout()

    plt.savefig("category_sales.png")
    plt.show()


# Top 10 States by Sales
def state_sales(df):

    states = (
        df.groupby('State')['Sales']
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(10, 6))
    states.plot(kind='bar')

    plt.title("Top 10 States by Sales")
    plt.xlabel("State")
    plt.ylabel("Sales")
    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("state_sales.png")
    plt.show()


# Correlation Heatmap
def correlation_heatmap(df):

    numeric_df = df.select_dtypes(include=['number'])

    plt.figure(figsize=(10, 8))

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap='coolwarm',
        fmt='.2f'
    )

    plt.title("Correlation Heatmap")
    plt.tight_layout()

    plt.savefig("heatmap.png")
    plt.show()
#category sales
def category_sales(df):
    category = (
        df.groupby('Category')['Sales']
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))
    category.plot(kind='bar')

    plt.title("Category Wise Sales")
    plt.xlabel("Category")
    plt.ylabel("Sales")
    plt.xticks(rotation=0)

    plt.tight_layout()

    plt.savefig("category_sales.png")
    plt.show()
#State sales
def state_sales(df):

    states = (
        df.groupby('State')['Sales']
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(10, 6))
    states.plot(kind='bar')

    plt.title("Top 10 States by Sales")
    plt.xlabel("State")
    plt.ylabel("Sales")
    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("state_sales.png")
    plt.show()