import pandas as pd
import sqlite3

print("🚀 Starting Data Loading Phase...")

# Load the cleaned data
df = pd.read_csv("cleaned_b2b_products.csv")
print("✅ Cleaned data loaded successfully!")

# Connect to SQLite database (creates one if it doesn't exist)
conn = sqlite3.connect("b2b_products.db")
cursor = conn.cursor()

# Create table (if not exists)
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price REAL,
    availability TEXT
)
""")

# Insert data into the table
df.to_sql("products", conn, if_exists="replace", index=False)
conn.commit()

print("✅ Data successfully loaded into SQLite database 'b2b_products.db'!")

# Verify data loaded
result = cursor.execute("SELECT COUNT(*) FROM products").fetchone()
print(f"📦 Total records in database: {result[0]}")

conn.close()
print("🎯 Data loading completed!")
