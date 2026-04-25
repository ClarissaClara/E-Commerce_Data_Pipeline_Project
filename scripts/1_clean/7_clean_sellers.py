import pandas as pd

# load data 
sellers = pd.read_csv("data/raw/olist_sellers_dataset.csv")

# observe initial data basic information
print(sellers.info())

# remove duplicates
sellers =sellers.drop_duplicates()

# handle missing values by removing them
sellers = sellers.dropna(subset='seller_id')

# standardize text
sellers['seller_city'] = sellers['seller_city'].str.lower()

# cleaned data information
print(sellers.info())
print(sellers.shape)

# save cleaned data to csv
sellers.to_csv("data/processed/sellers_clean.csv", index=False)