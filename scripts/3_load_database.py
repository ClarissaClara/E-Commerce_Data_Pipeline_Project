# type on cmd "python --version"
# ctrl + shift + p, choose the one returned by the cmd
# in cmd type "python -m pip install psycopg2 sqlalchemy pandas"
import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("data/processed/final_data.csv")

# postgreSQL connection
engine = create_engine("postgresql://postgres:user@localhost:5432/ecommerce_db")

# load data
df.to_sql("orders_full", engine, if_exists="replace", index=False)