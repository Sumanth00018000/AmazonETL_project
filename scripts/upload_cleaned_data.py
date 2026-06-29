import pandas as pd
from sqlalchemy import create_engine

# Load cleaned dataset
df = pd.read_csv("data/cleaned/amazon_cleaned.csv")

# Connect to MySQL
engine = create_engine(
    "mysql+pymysql://root:BANKAIYONKO!18@localhost:3306/amazonproduct_reviews"
)

# Upload cleaned data
df.to_sql(
    "amazon_cleaned",
    con=engine,
    if_exists="replace",
    index=False
)

print("Cleaned data uploaded successfully!")