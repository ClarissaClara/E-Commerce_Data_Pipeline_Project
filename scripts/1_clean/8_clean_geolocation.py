import pandas as pd

# load data 
geolocation = pd.read_csv("data/raw/olist_geolocation_dataset.csv")

# observe initial data basic information
print(geolocation.info())

# remove duplicates
geolocation =geolocation.drop_duplicates()

# standardize text
geolocation['geolocation_city'] = geolocation['geolocation_city'].str.lower()

# cleaned data information
print(geolocation.info())
print(geolocation.shape)

# save cleaned data to csv
geolocation.to_csv("data/processed/geolocation_clean.csv", index=False)