import pandas as pd
import matplotlib.pyplot as plt

print("📊 Starting EDA on scraped data...")

# Load data
df = pd.read_csv("b2b_products.csv", encoding="utf-8", on_bad_lines="skip")

print("\n✅ Data Loaded Successfully!\n")
print(df.head())

# Basic info
print("\n--- Dataset Info ---")
print(df.info())
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Clean price column
df["price"] = (
    df["price"]
    .astype(str)
    .str.replace(r"[^0-9\.]", "", regex=True)  # remove non-numeric characters
    .astype(float)
)

# Summary stats
print("\n--- Price Summary ---")
print(df["price"].describe())

# Visualizations
plt.figure(figsize=(8,5))
plt.hist(df["price"], bins=10, edgecolor='black')
plt.title("Product Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Frequency")
plt.show()

# Availability count
df["availability"] = df["availability"].str.strip()
availability_counts = df["availability"].value_counts()

plt.figure(figsize=(6,4))
availability_counts.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Availability of Products")
plt.ylabel("Count")
plt.show()

df.to_csv("cleaned_b2b_products.csv", index=False)
print("\n✅ EDA Completed Successfully!")
