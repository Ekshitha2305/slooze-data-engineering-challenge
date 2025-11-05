import sqlite3
import pandas as pd

print("🔎 Connecting to database...")

# Connect to your SQLite database
conn = sqlite3.connect("b2b_products.db")

# Run a query to fetch data
query = "SELECT * FROM products LIMIT 5;"
df = pd.read_sql_query(query, conn)

print("\n✅ Top 5 records from database:")
print(df)

# Count total records
count_query = "SELECT COUNT(*) as total_records FROM products;"
count = pd.read_sql_query(count_query, conn)
print(f"\n📦 Total records in database: {count['total_records'][0]}")

# Close connection
conn.close()
print("\n🔒 Database connection closed.")
