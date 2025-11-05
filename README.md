# Slooze Data Engineering Challenge

## Overview
This solution demonstrates an **end-to-end data engineering workflow**. It scrapes product data from B2B marketplaces, cleans it, performs Exploratory Data Analysis (EDA), and loads the cleaned data into a SQLite database for querying.

**Tech Stack:** Python, Requests-HTML / Pyppeteer, Pandas, Matplotlib, SQLite

**Outputs:**
- `b2b_products.csv` – raw scraped data
- `cleaned_b2b_products.csv` – cleaned dataset
- `b2b_products.db` – SQLite database

---

## Part A: Web Scraper
- **Target:** B2B marketplaces (BooksToScrape, IndiaMART, Alibaba)  
- **Tech:** Python (`requests-html`, `pyppeteer`)  
- **Output:** `b2b_products.csv`  
- **Fields:** Product Name, Price, Availability  

---

## Part B: EDA
- **Analysis:** Python (`pandas`, `matplotlib`)  
- **Summary stats:** Price distribution, availability counts  

---

## 📊 Visualizations & Insights

### 1. Product Price Distribution
![Product Price Distribution](images/product_price_distribution.png)

- Prices range from low to high, with a median around **£33**.
- Observed some higher-priced products skewing the distribution slightly.

### 2. Availability of Products
![Availability of Products](images/product_availability.png)

- Most products are marked as **In stock**.
- No missing or ambiguous availability statuses were found.

> These visualizations provide a quick snapshot of pricing trends and stock availability for the scraped products.

---

## Part C: Data Loading & Querying
- **Database:** SQLite  
- **Tables:** `products`  
- **Purpose:** Store cleaned data for query and inspection  

---

## ⚡ How to Run the Full Workflow

All scripts are in the same folder: `slooze_data_engineering_project/`.  

Run the complete workflow sequentially:

```bash
# 1. Run Scraper
# Scrapes product data and saves it to b2b_products.csv
python scraper.py

# 2. Run EDA
# Cleans the data, performs exploratory data analysis, and generates visualizations
python eda.py

# 3. Load Data to Database
# Loads the cleaned data into the SQLite database b2b_products.db
python load_to_db.py

# 4. Query Database
# Retrieves records from the database for inspection
python query_db.py
