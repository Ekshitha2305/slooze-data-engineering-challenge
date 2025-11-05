import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

print("🔍 Collecting product data from BooksToScrape (mock B2B)...")

products = []
base_url = "https://books.toscrape.com/catalogue/page-{}.html"

for page in range(1, 4):  # scrape 3 pages
    print(f"Scraping page {page}...")
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    items = soup.find_all("article", class_="product_pod")

    for item in items:
        name = item.h3.a["title"]
        price = item.find("p", class_="price_color").text.strip()
        availability = item.find("p", class_="instock availability").text.strip()
        products.append({"name": name, "price": price, "availability": availability})

    time.sleep(1)

if products:
    df = pd.DataFrame(products)
    df.to_csv("b2b_products.csv", index=False)
    print(f"✅ Scraped {len(products)} products and saved to b2b_products.csv")
else:
    print("⚠️ No products found. Try again.")
