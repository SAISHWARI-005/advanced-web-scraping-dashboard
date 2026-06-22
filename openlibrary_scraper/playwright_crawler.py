import os
import json
import pandas as pd
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright

BASE_URL = "https://books.toscrape.com/"
MAX_PAGES = 5

os.makedirs("output", exist_ok=True)

books = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    for page_no in range(1, MAX_PAGES + 1):

        if page_no == 1:
            page_url = BASE_URL
        else:
            page_url = f"https://books.toscrape.com/catalogue/page-{page_no}.html"

        print(f"Opening: {page_url}")

        page.goto(page_url, wait_until="networkidle")

        products = page.locator("article.product_pod")
        total = products.count()

        for i in range(total):

            product = products.nth(i)

            title = product.locator("h3 a").get_attribute("title")

            price = product.locator("p.price_color").inner_text().strip()

            availability = (
                product.locator("p.instock.availability")
                .inner_text()
                .strip()
            )

            # ------------------------
            # Book URL
            # ------------------------

            href = product.locator("h3 a").get_attribute("href")

            if href.startswith("catalogue/"):
                book_url = urljoin(BASE_URL, href)
            else:
                book_url = urljoin(page_url, href)

            # ------------------------
            # Image URL
            # ------------------------

            src = product.locator("img").get_attribute("src")

            image_url = urljoin(page_url, src)

            books.append(
                {
                    "Title": title,
                    "Price": price,
                    "Availability": availability,
                    "Book_URL": book_url,
                    "Image_URL": image_url,
                }
            )

    browser.close()

df = pd.DataFrame(books)
df.drop_duplicates(inplace=True)

df.to_csv("output/playwright_books.csv", index=False)
df.to_excel("output/playwright_books.xlsx", index=False)

with open(
    "output/playwright_books.json",
    "w",
    encoding="utf-8",
) as f:
    json.dump(
        df.to_dict(orient="records"),
        f,
        indent=4,
        ensure_ascii=False,
    )

print(df.head())
print(f"Total books: {len(df)}")