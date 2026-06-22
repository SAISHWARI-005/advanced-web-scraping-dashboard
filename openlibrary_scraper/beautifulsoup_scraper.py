import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd
import json

# Base URL
BASE_URL = "https://books.toscrape.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Fetch homepage
response = requests.get(BASE_URL, headers=headers, timeout=20)
response.raise_for_status()

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

books = []

# Find all books
for book in soup.find_all("article", class_="product_pod"):

    # -----------------------------
    # Title
    # -----------------------------
    a_tag = book.find("h3").find("a")
    title = a_tag.get("title", "").strip()

    # -----------------------------
    # Book URL (Correct)
    # -----------------------------
    relative_book_url = a_tag.get("href", "").strip()
    book_url = urljoin(response.url, relative_book_url)

    # -----------------------------
    # Price
    # -----------------------------
    price = book.find("p", class_="price_color").get_text(strip=True)

    # -----------------------------
    # Availability
    # -----------------------------
    availability = (
        book.find("p", class_="instock availability")
        .get_text(strip=True)
    )

    # -----------------------------
    # Image URL (Correct)
    # -----------------------------
    img_tag = book.find("img")
    relative_image_url = img_tag.get("src", "").strip()
    image_url = urljoin(response.url, relative_image_url)

    books.append({
        "Title": title,
        "Price": price,
        "Availability": availability,
        "Book_URL": book_url,
        "Image_URL": image_url
    })

# Create DataFrame
df = pd.DataFrame(books)

# Save CSV
df.to_csv("beautifulsoup_books.csv", index=False)

# Save Excel
df.to_excel("beautifulsoup_books.xlsx", index=False)

# Save JSON with normal URLs
with open("beautifulsoup_books.json", "w", encoding="utf-8") as f:
    json.dump(
        df.to_dict(orient="records"),
        f,
        indent=4,
        ensure_ascii=False
    )

print("Scraping completed successfully!")
print(f"Books scraped: {len(df)}")

# Print URLs for verification
for _, row in df.iterrows():
    print(row["Book_URL"])