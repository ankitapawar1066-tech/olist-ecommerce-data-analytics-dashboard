



import pandas as pd
import os

# Load original product dataset
products = pd.read_csv(
    "dataset/raw/olist_products_dataset.csv"
)

print("Original dataset shape:", products.shape)

print("\nMissing values:")
print(products.isnull().sum())

# Fill missing product categories
products["product_category_name"] = (
    products["product_category_name"].fillna("Unknown")
)

# Verify the change
print("\nMissing values after cleaning:")
print(products.isnull().sum())
print("\nCleaned Products CSV saved successfully!")
print("Final shape:", products.shape)

import os

# Create cleaned folder if it doesn't exist
os.makedirs("dataset/cleaned", exist_ok=True)

# Save cleaned data as CSV
products.to_csv(
    "dataset/cleaned/products_cleaned.csv",
    index=False
)

print("Cleaned Products file saved successfully!")
print("Current working directory:", os.getcwd())
print("Products rows:", len(products))

os.makedirs("dataset/cleaned", exist_ok=True)

output_path = "dataset/cleaned/products_cleaned.csv"

products.to_csv(output_path, index=False)

print("File saved at:", os.path.abspath(output_path))
print("File exists:", os.path.exists(output_path))