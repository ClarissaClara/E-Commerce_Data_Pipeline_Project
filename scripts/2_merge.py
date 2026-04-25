import pandas as pd

orders = pd.read_csv("data/processed/orders_clean.csv")
customers = pd.read_csv("data/processed/customers_clean.csv")
order_payments = pd.read_csv("data/processed/order_payments_clean.csv")
order_reviews = pd.read_csv("data/processed/order_reviews_clean.csv")
order_items = pd.read_csv("data/processed/order_items_clean.csv")
products = pd.read_csv("data/processed/products_clean.csv")
sellers = pd.read_csv("data/processed/sellers_clean.csv")

# step 1: orders + customers
df = orders.merge(customers, on="customer_id")

# step 2: order payments
df = df.merge(order_payments, on="order_id")

# step 3: order reviews
df = df.merge(order_reviews, on="order_id")

# step 4: order items
df = df.merge(order_items, on="order_id")

# step 5: products
df = df.merge(products, on="product_id")

# step 6: sellers
df = df.merge(sellers, on="seller_id")

# save data to folder
df.to_csv("data/processed/final_data.csv", index=False)