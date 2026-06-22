# 🌐 Advanced Web Scraping Dashboard

An interactive **Web Scraping Dashboard** built with **Python, JavaScript, and Streamlit** that demonstrates multiple web scraping techniques on different websites using popular libraries and frameworks. The project collects structured data, downloads images, performs OCR (Optical Character Recognition), and exports results in multiple formats.

---

# 📌 Project Objectives

* Demonstrate web scraping using different libraries and frameworks.
* Compare scraping approaches across multiple tools.
* Extract structured information from websites.
* Download and process images.
* Perform OCR on downloaded images using Tesseract.
* Display results through an interactive Streamlit dashboard.
* Export data in CSV, Excel, and JSON formats.

---

# 🌍 Target Websites

## 1. Wikipedia

Libraries Used:

* Requests
* BeautifulSoup

Extracted Information:

* Page Title
* Page URL
* First Paragraph
* Image URLs

Generated Files:

* `wikipedia_pages.csv`
* `wikipedia_pages.xlsx`
* `wikipedia_pages.json`
* `wikipedia_images.csv`
* `wikipedia_images.xlsx`
* `wikipedia_images.json`

---

## 2. BooksToScrape

Website:
https://books.toscrape.com/

Libraries Used:

* BeautifulSoup
* Requests + lxml
* Selenium
* Playwright
* Puppeteer
* Scrapy

Extracted Information:

* Book Title
* Price
* Availability
* Book URL
* Image URL

Output Formats:

* CSV
* Excel (.xlsx)
* JSON

---

# 🔍 OCR Functionality

Downloaded book cover images are processed using **Tesseract OCR** to extract text from images.

Generated Files:

* `ocr_results.csv`
* `ocr_results.xlsx`
* `ocr_results.json`

---

# 🖥️ Streamlit Dashboard Features

* 📊 Interactive data visualization
* 📖 Wikipedia scraping results
* 📚 BooksToScrape results from multiple libraries
* 🖼️ Downloaded image gallery
* 🔤 OCR text viewer
* 📥 Download buttons for CSV, Excel, and JSON files
* 🎨 User-friendly interface with sidebar navigation

---

## 📁 Project Structure

```
WEB_SCRAPPING_PROJECT/
│── app.py
│── README.md
│── openlibrary_scraper/
│   ├── images/
│   ├── output/
│   ├── beautifulsoup_scraper.py
│   ├── requests_lxml.py
│   ├── selenium_crawler.py
│   ├── playwright_crawler.py
│   ├── puppeteer_crawler.js
│   ├── wiki_multi_crawl.py
│   ├── download_images.py
│   ├── ocr_tesseract.py
│   └── scrapy_project/
```

---

# 🚀 Technologies Used

* Python
* JavaScript (Node.js)
* Streamlit
* Requests
* BeautifulSoup
* lxml
* Selenium
* Playwright
* Puppeteer
* Scrapy
* Pandas
* Pillow
* Tesseract OCR

---

# ▶️ Running the Project

1. Install Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Install Node.js dependencies (if needed for Puppeteer):

   ```bash
   npm install
   ```

3. Launch the Streamlit dashboard:

   ```bash
   streamlit run app.py
   ```

4. Open the displayed local URL in your browser (typically `http://localhost:8501`).

---

# 📚 Educational Purpose

This project is designed for learning and demonstrating different web scraping techniques, data extraction workflows, OCR integration, and interactive visualization using Streamlit.

# Author
Saishwari Korade
