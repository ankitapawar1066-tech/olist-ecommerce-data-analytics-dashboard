
# import pandas as pd
# import os

# data_folder = "dataset/raw"

# for file in os.listdir(data_folder):

#     if file.endswith(".csv"):

#         file_path = os.path.join(data_folder, file)

#         df = pd.read_csv(file_path)

#         print("\n================================")
#         print("DATASET:", file)
#         print("================================")

#         print("Rows and Columns:", df.shape)

#         print("\nMissing Values:")
#         print(df.isnull().sum().sum())

#         print("\nDuplicate Rows:")
#         print(df.duplicated().sum())

#         print("\nColumn Names:")
#         print(df.columns.tolist())
        
# orders = pd.read_csv(
#     "dataset/raw/olist_orders_dataset.csv"
# )

# print("Missing values by column:")
# print(orders.isnull().sum())
# print(
#     orders[orders["order_delivered_customer_date"].isnull()]
#     ["order_status"]
#     .value_counts()
# )
# print(
#     orders[
#         (orders["order_status"] == "delivered") &
#         (orders["order_delivered_customer_date"].isnull())
#     ]
# )
# anomalies = orders[
#     (orders["order_status"] == "delivered") &
#     (orders["order_delivered_customer_date"].isnull())
# ]

# print(anomalies[
#     [
#         "order_id",
#         "order_approved_at",
#         "order_delivered_carrier_date",
#         "order_estimated_delivery_date"
#     ]
# ])

import pandas as pd

products = pd.read_csv(
    "dataset/raw/olist_products_dataset.csv"
)

# print("Missing values by column:")
# print(products.isnull().sum())

# print("\nTotal missing values:")
# print(products.isnull().sum().sum())

# print("\nDuplicate rows:")
# print(products.duplicated().sum())

# print(
#     products[
#         products["product_category_name"].isnull()
#     ].isnull().sum()
# )
# print(
#     products[
#         products["product_weight_g"].isnull()
#     ]
# )
products["product_category_name"] = (
    products["product_category_name"].fillna("Unknown")
)
print(products.isnull().sum())
