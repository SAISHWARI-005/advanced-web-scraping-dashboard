import os
import time
import json
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import ChromeDriverManager

# -----------------------------
# Configuration
# -----------------------------

BASE_URL = "https://books.toscrape.com/"
MAX_PAGES = 5

os.makedirs("output", exist_ok=True)

# -----------------------------
# Start Chrome
# -----------------------------

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.maximize_window()

books = []

# -----------------------------
# Crawl pages
# -----------------------------

for page in range(1, MAX_PAGES + 1):

    if page == 1:
        url = BASE_URL
    else:
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    print("Opening:", url)

    driver.get(url)

    time.sleep(2)

    products = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

    print("Books found:", len(products))

    for product in products:

        title = product.find_element(
            By.CSS_SELECTOR,
            "h3 a"
        ).get_attribute("title")

        price = product.find_element(
            By.CSS_SELECTOR,
            ".price_color"
        ).text

        availability = product.find_element(
            By.CSS_SELECTOR,
            ".availability"
        ).text.strip()

        book_link = product.find_element(
            By.CSS_SELECTOR,
            "h3 a"
        ).get_attribute("href")

        image = product.find_element(
            By.CSS_SELECTOR,
            "img"
        ).get_attribute("src")

        books.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Book_URL": book_link,
            "Image_URL": image
        })

driver.quit()

# -----------------------------
# Export using pandas
# -----------------------------

df = pd.DataFrame(books)

df.drop_duplicates(inplace=True)

df.to_csv(
    "output/selenium_books.csv",
    index=False
)

df.to_excel(
    "output/selenium_books.xlsx",
    index=False
)

with open("output/selenium_books.json", "w", encoding="utf-8") as f:
    json.dump(
        df.to_dict(orient="records"),
        f,
        indent=4,
        ensure_ascii=False
    )

print("\nDone!")
print(df.head())
print(f"\nTotal Books: {len(df)}")