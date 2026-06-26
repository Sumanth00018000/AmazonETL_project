import pandas as pd
from sqlalchemy  import create_engine
df = pd.read_csv("data/raw/amazon.csv")
print (df.head())
print (df.shape)
# Create MySQL connection
engine = create_engine(
    "mysql+pymysql://root:BANKAIYONKO!18@localhost:3306/amazonproduct_reviews"
)

# Upload DataFrame to MySQL
df.to_sql(
    "amazon_raw",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data uploaded successfully!")
# Check missing values
df.isnull().sum()

# Check data types
df.info()

# Check duplicate rows
df.duplicated().sum()

# Rename columns
df.columns

# Convert data types
df["discounted_price"] = ...

# Handle missing values
df.fillna(...)

df = pd.read_csv("data/raw/amazon.csv")

df_cleaned = df.copy()

# Clean df_cleaned
df_cleaned.drop_duplicates(inplace=True)
df_cleaned.fillna("", inplace=True)
#uploading the cleaned data to sql
df_cleaned.to_sql(
    "amazon_cleaned",
    con=engine,
    if_exists="replace",
    index=False
)