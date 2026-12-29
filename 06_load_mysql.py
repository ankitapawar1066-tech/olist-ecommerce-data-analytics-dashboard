import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ankita@1066",
    database="olist_analytics"
)

print("Connected to MySQL successfully!")

connection.close()
import pandas as pd
import mysql.connector

# Read cleaned Products CSV
df = pd.read_csv("dataset/cleaned/products_cleaned.csv")

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ankita@1066",
    database="olist_analytics"
)

cursor = connection.cursor()

# Create Products table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id VARCHAR(50) PRIMARY KEY,
    product_category_name VARCHAR(100),
    product_name_lenght FLOAT,
    product_description_lenght FLOAT,
    product_photos_qty FLOAT,
    product_weight_g FLOAT,
    product_length_cm FLOAT,
    product_height_cm FLOAT,
    product_width_cm FLOAT
)
""")

# Prepare insert query
query = """
INSERT INTO products VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

# Replace Pandas NaN with None (SQL NULL)
df = df.astype(object).where(pd.notna(df), None)

# Insert records
for row in df.itertuples(index=False, name=None):
    cursor.execute(query, row)

connection.commit()

print("Products data loaded successfully!")

cursor.close()
connection.close()