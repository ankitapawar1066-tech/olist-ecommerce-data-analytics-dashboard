
import pandas as pd

# Load customer dataset
customers = pd.read_csv(
    "dataset/raw/olist_customers_dataset.csv"
)

# Display first five records
print("CUSTOMER DATA")
print(customers.head())

# Check number of rows and columns
print("\nDataset Shape:")
print(customers.shape)

# Check column information
print("\nDataset Information:")
customers.info()

# Check missing values
print("\nMissing Values:")
print(customers.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(customers.duplicated().sum())

# Check unique customers
print("\nUnique Customers:")
print(customers["customer_unique_id"].nunique())

# Check duplicate customer IDs
print("\nDuplicate Customer IDs:")
print(customers["customer_id"].duplicated().sum())