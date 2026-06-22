import os
import pandas as pd
from PIL import Image
import pytesseract


# ---------------------------------------------------
# OPTIONAL:
# If Tesseract is not in your PATH on Windows,
# uncomment and update the following line:
#
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)
# ---------------------------------------------------

IMAGE_FOLDER = "images"
OUTPUT_FOLDER = "output"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

results = []

# Supported image extensions
valid_extensions = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp")

for filename in os.listdir(IMAGE_FOLDER):

    if not filename.lower().endswith(valid_extensions):
        continue

    image_path = os.path.join(IMAGE_FOLDER, filename)

    print(f"Processing: {image_path}")

    try:
        image = Image.open(image_path)

        extracted_text = pytesseract.image_to_string(image)

        results.append({
            "Image_Name": filename,
            "Image_Path": image_path,
            "Extracted_Text": extracted_text.strip()
        })

    except Exception as e:
        results.append({
            "Image_Name": filename,
            "Image_Path": image_path,
            "Extracted_Text": f"ERROR: {e}"
        })

# ---------------------------------------
# Save results using pandas
# ---------------------------------------

df = pd.DataFrame(results)

df.to_csv(
    os.path.join(OUTPUT_FOLDER, "ocr_results.csv"),
    index=False
)

df.to_excel(
    os.path.join(OUTPUT_FOLDER, "ocr_results.xlsx"),
    index=False
)

df.to_json(
    os.path.join(OUTPUT_FOLDER, "ocr_results.json"),
    orient="records",
    indent=4
)

print("\nOCR completed successfully!")
print(df)