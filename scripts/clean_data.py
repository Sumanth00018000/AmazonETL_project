import pandas as pd

# Load the raw dataset
df = pd.read_csv("data/raw/amazon.csv")

# Create a copy for cleaning
df_cleaned = df.copy()

print("Dataset loaded successfully!")
print(df_cleaned.head())
print("\nRows with missing rating_count:")
print(df_cleaned[df_cleaned["rating_count"].isnull()])
# Fill missing rating_count values with 0
df_cleaned["rating_count"] = df_cleaned["rating_count"].fillna("0")

# Verify
print("\nMissing Values After Cleaning")
print(df_cleaned["rating_count"].isnull().sum())
# Clean discounted_price
df_cleaned["discounted_price"] = (
    df_cleaned["discounted_price"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Clean actual_price
df_cleaned["actual_price"] = (
    df_cleaned["actual_price"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Check the data types
print("\nData Types After Price Conversion")
print(df_cleaned[["discounted_price", "actual_price"]].dtypes)
# Clean discount_percentage
df_cleaned["discount_percentage"] = (
    df_cleaned["discount_percentage"]
    .str.replace("%", "", regex=False)
    .astype(float)
)

print("\nDiscount Percentage Data Type")
print(df_cleaned["discount_percentage"].dtype)
# Convert rating to float
 # Show invalid rating values
print("\nInvalid Rating Values")
print(df_cleaned[df_cleaned["rating"] == "|"])

# Replace "|" with missing values
df_cleaned["rating"] = df_cleaned["rating"].replace("|", pd.NA)

# Convert safely to numeric
df_cleaned["rating"] = pd.to_numeric(
    df_cleaned["rating"],
    errors="coerce"
)

print("\nRating Data Type")
print(df_cleaned["rating"].dtype)

print("\nMissing Ratings")
print(df_cleaned["rating"].isnull().sum())
# Save cleaned dataset
df_cleaned.to_csv(
    "data/cleaned/amazon_cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")