import pandas as pd

# load data 
products  = pd.read_csv("data/raw/olist_products_dataset.csv")

# observe initial data basic information
print("Products basic information:", products.info())

# remove duplicates
products = products.drop_duplicates()

# handle missing values by imputing them
products['product_category_name'] = products['product_category_name'].fillna('unknown')

# cleaned data information
print("Products basic information:", products.info())
print(products.shape)

# save cleaned data to csv
products.to_csv("data/processed/products_clean.csv", index=False)