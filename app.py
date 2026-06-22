import streamlit as st
import pandas as pd
import os
import json
from PIL import Image

# ---------------------------------------------------
# Page Config
# ---------------------------------------------------
st.set_page_config(
    page_title="Web Scraping Dashboard",
    page_icon="🌐",
    layout="wide"
)

# ---------------------------------------------------
# Custom CSS
# ---------------------------------------------------
st.markdown("""
<style>
.stApp{
    background-color:#f4f8fb;
}

h1,h2,h3{
    color:#0B5394;
}

.block{
    background:white;
    padding:18px;
    border-radius:12px;
    border:1px solid #dcdcdc;
    margin-bottom:10px;
}

div[data-testid="stSidebar"]{
    background:#0B5394;
}

div[data-testid="stSidebar"] *{
    color:white;
}

.stButton>button{
    background:#0B5394;
    color:white;
    border-radius:8px;
}

.stDownloadButton>button{
    background:#1E88E5;
    color:white;
    border-radius:8px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Helper Functions
# ---------------------------------------------------

def show_csv(path):
    if os.path.exists(path):
        try:
            df = pd.read_csv(path)
            st.dataframe(df, use_container_width=True)
        except Exception as e:
            st.error(e)
    else:
        st.warning(f"{path} not found")


def show_json(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            st.json(json.load(f))
    else:
        st.warning(f"{path} not found")


def show_downloads(csv_path=None, excel_path=None, json_path=None):

    c1, c2, c3 = st.columns(3)

    if csv_path and os.path.exists(csv_path):
        with open(csv_path, "rb") as f:
            c1.download_button(
                "📄 Download CSV",
                f,
                file_name=os.path.basename(csv_path)
            )

    if excel_path and os.path.exists(excel_path):
        with open(excel_path, "rb") as f:
            c2.download_button(
                "📊 Download Excel",
                f,
                file_name=os.path.basename(excel_path)
            )

    if json_path and os.path.exists(json_path):
        with open(json_path, "rb") as f:
            c3.download_button(
                "🗂 Download JSON",
                f,
                file_name=os.path.basename(json_path)
            )


# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

st.sidebar.title("🌐 Web Scraping Dashboard")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📖 Wikipedia",
        "📚 BooksToScrape",
        "🖼 OCR Results",
        "🖼 Downloaded Images"
    ]
)

# ---------------------------------------------------
# HOME
# ---------------------------------------------------

if page == "🏠 Home":

    st.title("🌐 Advanced Web Scraping Dashboard")

    c1, c2 = st.columns(2)

    with c1:
        st.info("""
### 📖 Wikipedia

Libraries Used

- Requests
- BeautifulSoup

Features

- Multi-page crawling
- Page URL extraction
- Image URL extraction
- CSV Export
- Excel Export
- JSON Export
        """)

    with c2:
        st.success("""
### 📚 BooksToScrape

Libraries Used

- BeautifulSoup
- Requests
- lxml
- Scrapy
- Selenium
- Playwright
- Puppeteer
- pandas
- OCR

Features

- Multiple navigation
- Book extraction
- Image extraction
- Price extraction
- OCR
- CSV
- Excel
- JSON
        """)

    st.divider()

    st.subheader("📊 Implemented Technologies")

    tech1, tech2, tech3, tech4 = st.columns(4)

    tech1.metric("Libraries", "9+")
    tech2.metric("Websites", "2")
    tech3.metric("OCR", "Tesseract")
    tech4.metric("Exports", "CSV/XLSX/JSON")

# ---------------------------------------------------
# WIKIPEDIA
# ---------------------------------------------------

elif page == "📖 Wikipedia":

    st.title("📖 Wikipedia Scraping Results")

    option = st.selectbox(
        "Choose Dataset",
        [
            "Pages",
            "Images"
        ]
    )

    if option == "Pages":

        csv_file = "wikipedia_pages.csv"
        excel_file = "wikipedia_pages.xlsx"
        json_file = "wikipedia_pages.json"

        show_csv(csv_file)

        show_downloads(
            csv_file,
            excel_file,
            json_file
        )

    else:

        csv_file = "wikipedia_images.csv"
        excel_file = "wikipedia_images.xlsx"
        json_file = "wikipedia_images.json"

        show_csv(csv_file)

        show_downloads(
            csv_file,
            excel_file,
            json_file
        )

# ---------------------------------------------------
# BOOKS TO SCRAPE
# ---------------------------------------------------

elif page == "📚 BooksToScrape":

    st.title("📚 Books To Scrape")

    library = st.selectbox(
        "Choose Library",
        [
            "BeautifulSoup",
            "Requests + lxml",
            "Selenium",
            "Playwright",
            "Scrapy",
            "Puppeteer"
        ]
    )

    if library == "BeautifulSoup":

        csv_file = "openlibrary_scraper/beautifulsoup_books.csv"
        excel_file = "openlibrary_scraper/beautifulsoup_books.xlsx"
        json_file = "openlibrary_scraper/beautifulsoup_books.json"

        show_csv(csv_file)

        show_downloads(
            csv_file,
            excel_file,
            json_file
        )

    elif library == "Requests + lxml":

        csv_file = "openlibrary_scraper/output/books_data.csv"
        excel_file = "openlibrary_scraper/output/books_data.xlsx"
        json_file = "openlibrary_scraper/output/books_data.json"

        show_csv(csv_file)

        show_downloads(
            csv_file,
            excel_file,
            json_file
        )

    elif library == "Selenium":

        csv_file = "openlibrary_scraper/output/selenium_books.csv"
        excel_file = "openlibrary_scraper/output/selenium_books.xlsx"
        json_file = "openlibrary_scraper/output/selenium_books.json"

        show_csv(csv_file)

        show_downloads(
            csv_file,
            excel_file,
            json_file
        )
    elif library == "Playwright":

        csv_file = "openlibrary_scraper/output/playwright_books.csv"
        excel_file = "openlibrary_scraper/output/playwright_books.xlsx"
        json_file = "openlibrary_scraper/output/playwright_books.json"

        st.subheader("🎭 Playwright Scraping Results")

        show_csv(csv_file)

        show_downloads(
            csv_file,
            excel_file,
            json_file
        )

    elif library == "Scrapy":

        csv_file = "openlibrary_scraper/scrapy_project/books.csv"
        excel_file = "openlibrary_scraper/scrapy_project/books.xlsx"
        json_file = "openlibrary_scraper/scrapy_project/books.json"

        st.subheader("🕷️ Scrapy Scraping Results")

        show_csv(csv_file)

        show_downloads(
            csv_file,
            excel_file,
            json_file
        )

    elif library == "Puppeteer":

        csv_file = "openlibrary_scraper/output/puppeteer_books.csv"
        excel_file = "openlibrary_scraper/output/puppeteer_books.xlsx"
        json_file = "openlibrary_scraper/output/puppeteer_books.json"

        st.subheader("🤖 Puppeteer Scraping Results")

        # Show CSV if available, otherwise JSON
        if os.path.exists(csv_file):
            show_csv(csv_file)
        elif os.path.exists(json_file):
            show_json(json_file)
        else:
            st.warning("No Puppeteer output files found.")

        show_downloads(
            csv_file,
            excel_file,
            json_file
        )

# ---------------------------------------------------
# OCR RESULTS
# ---------------------------------------------------

elif page == "🖼 OCR Results":

    st.title("🔤 OCR Extracted Text")

    csv_file = "openlibrary_scraper/output/ocr_results.csv"
    excel_file = "openlibrary_scraper/output/ocr_results.xlsx"
    json_file = "openlibrary_scraper/output/ocr_results.json"

    if os.path.exists(csv_file):
        st.success("OCR results loaded successfully.")
        show_csv(csv_file)
    else:
        st.info("OCR CSV file not found.")

    show_downloads(
        csv_file,
        excel_file,
        json_file
    )

# ---------------------------------------------------
# DOWNLOADED IMAGES
# ---------------------------------------------------

elif page == "🖼 Downloaded Images":

    st.title("🖼 Downloaded Book Images")

    image_folder = "openlibrary_scraper/images"

    if os.path.exists(image_folder):

        image_files = sorted(os.listdir(image_folder))

        if len(image_files) == 0:
            st.info("No images found.")
        else:

            cols = st.columns(4)

            idx = 0

            for image_name in image_files:

                if image_name.lower().endswith(
                    (".jpg", ".jpeg", ".png", ".webp")
                ):

                    image_path = os.path.join(
                        image_folder,
                        image_name
                    )

                    with cols[idx % 4]:

                        try:

                            img = Image.open(image_path)

                            st.image(
                                img,
                                caption=image_name,
                                use_container_width=True
                            )

                        except Exception:

                            st.write(image_name)

                    idx += 1

    else:

        st.warning(
            "Image folder not found:\n"
            "openlibrary_scraper/images"
        )

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.markdown("---")

st.markdown(
    """
<div style="text-align:center; color:gray;">

### 🌐 Advanced Web Scraping Dashboard

Implemented Libraries:

✅ Requests  
✅ BeautifulSoup  
✅ lxml  
✅ Scrapy  
✅ Selenium  
✅ Playwright  
✅ Puppeteer  
✅ pandas  
✅ Tesseract OCR  

Websites Demonstrated:

📖 Wikipedia  
📚 BooksToScrape

Exports Supported:

📄 CSV &nbsp;&nbsp;&nbsp;
📊 Excel (.xlsx) &nbsp;&nbsp;&nbsp;
🗂️ JSON

</div>
""",
    unsafe_allow_html=True,
)