import pandas as pd
import os

# -----------------------------
# Load Dataset
# -----------------------------

current_dir = os.path.dirname(__file__)

csv_path = os.path.join(
    current_dir,
    "..",
    "Data",
    "salesdata.csv"
)

# Read tab-separated file
df = pd.read_csv(csv_path, sep='\t')

print("Dataset Loaded Successfully!\n")

# -----------------------------
# Clean Column Names
# -----------------------------

df.columns = df.columns.str.strip()

print("Columns:")
print(df.columns.tolist())

# -----------------------------
# Convert Date Column
# -----------------------------

df['Date'] = pd.to_datetime(
    df['Date'],
    format='%d-%m-%Y',
    errors='coerce'
)

# -----------------------------
# Missing Values Before Cleaning
# -----------------------------

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# -----------------------------
# Fill Missing Values
# -----------------------------

# Product Name -> Mode
df['Product_Name'] = df['Product_Name'].fillna(
    df['Product_Name'].mode()[0]
)

# Quantity -> Median
df['Quantity'] = df['Quantity'].fillna(
    df['Quantity'].median()
)

# Price -> Median
df['Price'] = df['Price'].fillna(
    df['Price'].median()
)

# Date -> Forward Fill
df['Date'] = df['Date'].ffill()

# -----------------------------
# Remove Duplicate Rows
# -----------------------------

duplicates = df.duplicated().sum()

print(f"\nDuplicate Rows Found: {duplicates}")

df.drop_duplicates(inplace=True)

# -----------------------------
# Missing Values After Cleaning
# -----------------------------

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# -----------------------------
# Dataset Information
# -----------------------------

print("\nDataset Shape:")
print(df.shape)

#------------------------------
# Sort dataset by Date
#------------------------------
df = df.sort_values(by='Date')

# Reset index
df = df.reset_index(drop=True)


# -----------------------------
# Save Cleaned Dataset
# -----------------------------

output_path = os.path.join(
    current_dir,
    "..",
    "Data",
    "cleaned_salesdata.csv"
)

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print(f"Saved to: {output_path}")