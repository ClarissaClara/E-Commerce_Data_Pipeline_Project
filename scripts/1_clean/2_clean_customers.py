import pandas as pd

# load data 
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")

# observe initial data basic information
print("Customers basic information:", customers.info())

# remove duplicates
customers = customers.drop_duplicates()

# handle missing values by removing them
customers = customers.dropna(subset=['customer_id'])

# standardize text
customers['customer_city'] = customers['customer_city'].str.lower()

# cleaned data information
print("Customers basic information:", customers.info())
print(customers.shape)

# save cleaned data to csv
customers.to_csv("data/processed/customers_clean.csv", index=False)