import pandas as pd

# load data 
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")

# observe initial data basic information
print("Orders basic information:", orders.info())

# remove duplicates
orders = orders.drop_duplicates()

# handle missing values by removing them
orders = orders.dropna(subset=['order_id', 'customer_id'])

# convert temporal data into datetime data format
date_cols = [
    'order_purchase_timestamp',
    'order_approved_at',
    'order_delivered_carrier_date',
    'order_delivered_customer_date',
    'order_estimated_delivery_date'
]
for col in date_cols:
    orders[col] = pd.to_datetime(orders[col], errors='coerce')

# cleaned data information
print("Orders basic information:", orders.info())
print(orders.shape)

# save cleaned data to csv
orders.to_csv("data/processed/orders_clean.csv", index=False)