
from pathlib import Path
import pandas as pd
import mysql.connector

# 1. Dataset folder
BASE_DIR = Path(__file__).resolve().parent.parent
folder = BASE_DIR / "dataset" / "cleaned"

# 2. MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ankita@1066",
    database="olist_analytics"
)

cursor = conn.cursor()

# 3. CSV files
files = {
    "customers": "olist_customers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "category_translation": "product_category_name_translation.csv"
}

# 4. Load CSV files into MySQL
for table, filename in files.items():

    print(f"\nLoading {table}...")

    file_path = folder / filename
    df = pd.read_csv(file_path)

    # Identify date columns
    for col in df.columns:
        if "date" in col.lower() or "timestamp" in col.lower():
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # Replace missing values
    df = df.astype(object).where(pd.notna(df), None)

    # Define SQL column types
    columns = []

    for col, dtype in zip(df.columns, df.dtypes):

        if pd.api.types.is_datetime64_any_dtype(dtype):
            sql_type = "DATETIME"
        elif pd.api.types.is_integer_dtype(dtype):
            sql_type = "BIGINT"
        elif pd.api.types.is_float_dtype(dtype):
            sql_type = "DOUBLE"
        else:
            sql_type = "TEXT"

        columns.append(f"`{col}` {sql_type}")

    # Create MySQL table
    cursor.execute(f"DROP TABLE IF EXISTS `{table}`")

    create_query = f"""
    CREATE TABLE `{table}` (
        {', '.join(columns)}
    )
    """

    cursor.execute(create_query)

    # Insert records
    column_names = ", ".join(f"`{col}`" for col in df.columns)
    placeholders = ", ".join(["%s"] * len(df.columns))

    insert_query = f"""
    INSERT INTO `{table}` ({column_names})
    VALUES ({placeholders})
    """

    for start in range(0, len(df), 1000):

        batch = df.iloc[start:start+1000]

        data = [
            tuple(
                value.to_pydatetime()
                if isinstance(value, pd.Timestamp)
                else value
                for value in row
            )
            for row in batch.itertuples(index=False, name=None)
        ]

        cursor.executemany(insert_query, data)

    conn.commit()

    print(f"{table} loaded successfully!")
    print("Records:", len(df))

# 5. Close connection
cursor.close()
conn.close()

print("\nAll 8 tables loaded successfully!")
