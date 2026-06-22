import os
import time
import json
import requests
import pandas as pd
from lxml import html
from urllib.parse import urljoin

# ------------------------------------
# Configuration
# ------------------------------------
BASE_URL = "https://books.toscrape.com/"
START_URL = "https://books.toscrape.com/catalogue/page-{}.html"

HEADERS = {
    "User-Agent": "Educational BooksToScrape Scraper/1.0"
}

MAX_PAGES = 5       # Number of pages to crawl
DELAY_SECONDS = 1   # Delay between requests

# ------------------------------------
# Create output directory
# ------------------------------------
os.makedirs("output", exist_ok=True)

books = []

# ------------------------------------
# Crawl multiple pages
# ------------------------------------
for page_no in range(1, MAX_PAGES + 1):

    if page_no == 1:
        url = BASE_URL
    else:
        url = START_URL.format(page_no)

    print(f"Scraping: {url}")

    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=20
        )
        response.raise_for_status()

    except Exception as e:
        print("Error:", e)
        continue

    tree = html.fromstring(response.content)

    products = tree.xpath("//article[@class='product_pod']")

    print(f"Books found: {len(products)}")

    for product in products:

        title = product.xpath(".//h3/a/@title")
        title = title[0] if title else ""

        price = product.xpath(".//p[@class='price_color']/text()")
        price = price[0] if price else ""

        availability = product.xpath(".//p[contains(@class,'availability')]/text()")
        availability = " ".join(
            [a.strip() for a in availability if a.strip()]
        )

        relative_book = product.xpath(".//h3/a/@href")
        relative_book = relative_book[0] if relative_book else ""

        book_url = urljoin(url, relative_book)

        relative_image = product.xpath(".//img/@src")
        relative_image = relative_image[0] if relative_image else ""

        image_url = urljoin(BASE_URL, relative_image)

        books.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Book_URL": book_url,
            "Image_URL": image_url
        })

    time.sleep(DELAY_SECONDS)

# ------------------------------------
# Create DataFrame
# ------------------------------------
df = pd.DataFrame(books)

# Remove duplicates
df.drop_duplicates(inplace=True)

# ------------------------------------
# Export files
# ------------------------------------
df.to_csv(
    "output/books_data.csv",
    index=False
)

df.to_excel(
    "output/books_data.xlsx",
    index=False
)

with open("output/books_data.json", "w", encoding="utf-8") as f:
    json.dump(
        df.to_dict(orient="records"),
        f,
        indent=4,
        ensure_ascii=False
    )

print("\nScraping completed successfully!")
print(f"Total books collected: {len(df)}")
print("Files saved in the 'output' folder.")