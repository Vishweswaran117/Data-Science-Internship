import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -----------------------------
# Load Cleaned Dataset
# -----------------------------

current_dir = os.path.dirname(__file__)

file_path = os.path.join(
    current_dir,
    "..",
    "Data",
    "cleaned_salesdata.csv"
)

df = pd.read_csv(file_path)

# -----------------------------
# Create Output Folder
# -----------------------------

output_dir = os.path.join(
    current_dir,
    "..",
    "Output"
)

os.makedirs(output_dir, exist_ok=True)

# -----------------------------
# Convert Date Column
# -----------------------------

df['Date'] = pd.to_datetime(df['Date'])

# Style
sns.set_style("whitegrid")

# -----------------------------
# 1. Total Quantity Sold by Product
# -----------------------------

plt.figure(figsize=(10, 5))

sns.barplot(
    x='Product_Name',
    y='Quantity',
    data=df,
    estimator=sum
)

plt.title("Total Quantity Sold by Product")
plt.xlabel("Product Name")
plt.ylabel("Quantity")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(output_dir, "total_quantity_sold.png"),
    bbox_inches='tight'
)

plt.close()

# -----------------------------
# 2. Product Distribution Pie Chart
# -----------------------------

plt.figure(figsize=(8, 8))

df['Product_Name'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title("Product Distribution")
plt.ylabel("")

plt.savefig(
    os.path.join(output_dir, "product_distribution.png"),
    bbox_inches='tight'
)

plt.close()

# -----------------------------
# 3. Price Distribution Histogram
# -----------------------------

plt.figure(figsize=(8, 5))

sns.histplot(
    df['Price'],
    bins=20,
    kde=True
)

plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")

plt.savefig(
    os.path.join(output_dir, "price_distribution.png"),
    bbox_inches='tight'
)

plt.close()

# -----------------------------
# 4. Quantity Distribution Histogram
# -----------------------------

plt.figure(figsize=(8, 5))

sns.histplot(
    df['Quantity'],
    bins=20,
    kde=True
)

plt.title("Quantity Distribution")
plt.xlabel("Quantity")
plt.ylabel("Frequency")

plt.savefig(
    os.path.join(output_dir, "quantity_distribution.png"),
    bbox_inches='tight'
)

plt.close()

# -----------------------------
# 5. Monthly Sales Trend
# -----------------------------

df['Month'] = df['Date'].dt.to_period('M')

monthly_sales = (
    df.groupby('Month')['Price']
    .sum()
    .reset_index()
)

monthly_sales['Month'] = monthly_sales['Month'].astype(str)

plt.figure(figsize=(12, 5))

sns.lineplot(
    x='Month',
    y='Price',
    data=monthly_sales,
    marker='o'
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(output_dir, "monthly_sales_trend.png"),
    bbox_inches='tight'
)

plt.close()

# -----------------------------
# 6. Correlation Heatmap
# -----------------------------

plt.figure(figsize=(6, 4))

sns.heatmap(
    df[['Quantity', 'Price']].corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")

plt.savefig(
    os.path.join(output_dir, "correlation_heatmap.png"),
    bbox_inches='tight'
)

plt.close()

# -----------------------------
# 7. Boxplot for Outlier Detection
# -----------------------------

plt.figure(figsize=(8, 5))

sns.boxplot(
    x=df['Price']
)

plt.title("Price Outliers")

plt.savefig(
    os.path.join(output_dir, "price_outliers.png"),
    bbox_inches='tight'
)

plt.close()

# -----------------------------
# 8. Top 10 Highest Price Records
# -----------------------------

top10 = df.nlargest(10, 'Price')

plt.figure(figsize=(10, 5))

sns.barplot(
    x='Product_Name',
    y='Price',
    data=top10
)

plt.title("Top 10 Highest Price Records")
plt.xlabel("Product Name")
plt.ylabel("Price")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(output_dir, "top10_highest_price.png"),
    bbox_inches='tight'
)

plt.close()

# -----------------------------
# Success Message
# -----------------------------

print("\nData Visualization Completed Successfully!")
print(f"Charts saved in: {output_dir}")

print("\nGenerated Files:")
print("1. total_quantity_sold.png")
print("2. product_distribution.png")
print("3. price_distribution.png")
print("4. quantity_distribution.png")
print("5. monthly_sales_trend.png")
print("6. correlation_heatmap.png")
print("7. price_outliers.png")
print("8. top10_highest_price.png")