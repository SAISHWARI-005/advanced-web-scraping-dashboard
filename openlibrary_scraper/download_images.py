import os
import requests
import pandas as pd

# -----------------------------
# Configuration
# -----------------------------
INPUT_JSON = "output/playwright_books.json"  # Change if using another JSON file
IMAGE_FOLDER = "images"
MAX_IMAGES = 20

# -----------------------------
# Create images folder automatically
# -----------------------------
os.makedirs(IMAGE_FOLDER, exist_ok=True)

# -----------------------------
# Load scraped data
# -----------------------------
try:
    df = pd.read_json(INPUT_JSON)
except Exception as e:
    print(f"Error reading {INPUT_JSON}: {e}")
    exit()

# -----------------------------
# Download images
# -----------------------------
downloaded = 0

for index, row in df.iterrows():

    if downloaded >= MAX_IMAGES:
        break

    image_url = row.get("Image_URL", "")

    if not image_url:
        continue

    try:
        response = requests.get(image_url, timeout=20)
        response.raise_for_status()

        extension = os.path.splitext(image_url)[1]
        if extension == "":
            extension = ".jpg"

        filename = os.path.join(
            IMAGE_FOLDER,
            f"book_{downloaded + 1}{extension}"
        )

        with open(filename, "wb") as f:
            f.write(response.content)

        print(f"Downloaded: {filename}")
        downloaded += 1

    except Exception as e:
        print(f"Failed to download {image_url}")
        print(e)

print("\nFinished!")
print(f"Total images downloaded: {downloaded}")