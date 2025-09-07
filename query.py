import pandas as pd
from sqlalchemy import create_engine

# Load cleaned CSV
df = pd.read_csv("Luxury_Housing_Bangalore_Cleaned.csv")

# Database connection (change user, password, host, dbname)
engine = create_engine("postgresql+psycopg2://postgres:Edison@localhost:5432/house_sales")

# Load into SQL (replace with your schema & table name)
df.to_sql("luxury_housing", engine, if_exists="replace", index=False)

print("✅ Data loaded into PostgreSQL")