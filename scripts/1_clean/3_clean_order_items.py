import pandas as pd

# load data 
items = pd.read_csv("data/raw/olist_order_items_dataset.csv")

# observe initial data basic information
print("Items basic information:", items.info())

# remove duplicates
items = items.drop_duplicates()

# handle missing values by removing them
items = items.dropna(subset=['order_id', 'product_id'])

# fix datetime and numeric columns
items['shipping_limit_date'] =pd.to_datetime(items['shipping_limit_date'], errors='coerce')
items['price'] = pd.to_numeric(items['price'], errors='coerce')
items['freight_value'] = pd.to_numeric(items['freight_value'], errors='coerce')

# cleaned data information
print("Items basic information:", items.info())
print(items.shape)

# save cleaned data to csv
items.to_csv("data/processed/order_items_clean.csv", index=False)