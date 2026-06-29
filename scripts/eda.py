import pandas as pd

# Load the dataset
df = pd.read_csv("data/raw/amazon.csv")

# Display the first 5 rows
print(df.head())

# Display dataset information
print("\nDataset Information")
df.info()

# Display the shape
print("\nShape of Dataset")
print(df.shape)
# Display column names
print("\nColumn Names")
print(df.columns)

# Display statistical summary
print("\nStatistical Summary")
print(df.describe(include="all"))

# Check missing values
print("\nMissing Values")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows")
print(df.duplicated().sum())

# Count unique values
print("\nUnique Values")
print(df.nunique())