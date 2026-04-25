import pandas as pd

# load data 
reviews  = pd.read_csv("data/raw/olist_order_reviews_dataset.csv")

# observe initial data basic information
print("Reviews basic information:", reviews .info())

# remove duplicates
reviews = reviews.drop_duplicates()

# handle missing values by removing them
reviews = reviews.dropna(subset=['order_id'])

# data validation 
reviews = reviews[reviews['review_score'].between(1, 5)]

# fix datetime columns
reviews['review_creation_date'] = pd.to_datetime(reviews['review_creation_date'], errors='coerce')
reviews['review_answer_timestamp'] = pd.to_datetime(reviews['review_answer_timestamp'], errors='coerce')

# cleaned data information
print("Reviews basic information:", reviews .info())
print(reviews.shape)

# save cleaned data to csv
reviews.to_csv("data/processed/order_reviews_clean.csv", index=False)