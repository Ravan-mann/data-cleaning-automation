import pandas as pd

# Load dataset
df = pd.read_csv("customers.csv")

print("Original Data:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing Age with average
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Fill missing City
df["City"] = df["City"].fillna("Unknown")

# Save cleaned data
df.to_csv("cleaned_customers.csv", index=False)

# Summary
print("\nData Cleaning Summary")
print("-" * 25)
print("Total Records:", len(df))
print("Average Age:", round(df["Age"].mean(), 2))
print("Total Sales:", df["Sales"].sum())

print("\nCleaned data saved as cleaned_customers.csv")