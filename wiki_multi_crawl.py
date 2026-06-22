import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd
import time
import json

# ---------------------------------------------------
# Configuration
# ---------------------------------------------------

BASE_URL = "https://en.wikipedia.org"
START_URL = "https://en.wikipedia.org/wiki/Web_scraping"

HEADERS = {
    "User-Agent": "Educational Wikipedia Scraper/1.0"
}

MAX_PAGES = 20

visited = set()
queue = [START_URL]

page_data = []
image_data = []

# ---------------------------------------------------
# Crawling
# ---------------------------------------------------

while queue and len(visited) < MAX_PAGES:

    current_url = queue.pop(0)

    if current_url in visited:
        continue

    print(f"Visiting: {current_url}")

    visited.add(current_url)

    try:
        response = requests.get(
            current_url,
            headers=HEADERS,
            timeout=15
        )

        response.raise_for_status()

    except Exception as e:
        print(f"Skipping {current_url}")
        print(e)
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    # ---------------------------------------------------
    # Title
    # ---------------------------------------------------

    title_tag = soup.find("h1")

    title = (
        title_tag.get_text(strip=True)
        if title_tag
        else "No Title"
    )

    # ---------------------------------------------------
    # First Meaningful Paragraph
    # ---------------------------------------------------

    first_paragraph = ""

    content = soup.find("div", id="mw-content-text")

    if content:

        paragraphs = content.find_all("p")

        for p in paragraphs:

            text = p.get_text(" ", strip=True)

            # Skip empty paragraphs
            if len(text) > 20:
                first_paragraph = text
                break

    # ---------------------------------------------------
    # Save Page Data
    # ---------------------------------------------------

    page_data.append({

        "Title": title,

        "Page_URL": current_url,

        "First_Paragraph": first_paragraph

    })

    # ---------------------------------------------------
    # Collect Images
    # ---------------------------------------------------

    for img in soup.find_all("img"):

        src = img.get("src")

        if not src:
            continue

        if src.startswith("//"):

            src = "https:" + src

        elif src.startswith("/"):

            src = urljoin(BASE_URL, src)

        image_data.append({

            "Page_Title": title,

            "Page_URL": current_url,

            "Image_URL": src

        })

    # ---------------------------------------------------
    # Queue Internal Links
    # ---------------------------------------------------

    for link in soup.select("a[href^='/wiki/']"):

        href = link.get("href")

        if not href:
            continue

        # Skip namespaces
        if ":" in href:
            continue

        next_url = urljoin(BASE_URL, href)

        if (
            next_url not in visited
            and next_url not in queue
        ):
            queue.append(next_url)

    time.sleep(1)

# ---------------------------------------------------
# Save Page Data
# ---------------------------------------------------

pages_df = pd.DataFrame(page_data)

pages_df.fillna("", inplace=True)

pages_df.to_csv(
    "wikipedia_pages.csv",
    index=False
)

pages_df.to_excel(
    "wikipedia_pages.xlsx",
    index=False
)

with open(
    "wikipedia_pages.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        pages_df.to_dict(orient="records"),
        f,
        indent=4,
        ensure_ascii=False
    )

# ---------------------------------------------------
# Save Image Data
# ---------------------------------------------------

images_df = pd.DataFrame(image_data)

images_df.fillna("", inplace=True)

images_df.to_csv(
    "wikipedia_images.csv",
    index=False
)

images_df.to_excel(
    "wikipedia_images.xlsx",
    index=False
)

with open(
    "wikipedia_images.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        images_df.to_dict(orient="records"),
        f,
        indent=4,
        ensure_ascii=False
    )

# ---------------------------------------------------
# Summary
# ---------------------------------------------------

print("\n✅ Crawling Completed Successfully!")
print(f"Pages Scraped : {len(page_data)}")
print(f"Images Found  : {len(image_data)}")

print("\nGenerated Files:")
print("- wikipedia_pages.csv")
print("- wikipedia_pages.xlsx")
print("- wikipedia_pages.json")
print("- wikipedia_images.csv")
print("- wikipedia_images.xlsx")
print("- wikipedia_images.json")