import pandas as pd

# load data 
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")

# observe initial data basic information
print("Payments basic information:", payments.info())

# remove duplicates
payments = payments.drop_duplicates()

# handle missing values by removing them
payments = payments.dropna(subset=['order_id'])

# cleaned data information
print("Payments basic information:", payments.info())
print(payments.shape)

# save cleaned data to csv
payments.to_csv("data/processed/order_payments_clean.csv", index=False)