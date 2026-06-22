const puppeteer = require("puppeteer");
const fs = require("fs");
const XLSX = require("xlsx");

const BASE_URL = "https://books.toscrape.com/";
const MAX_PAGES = 5;

(async () => {
  const browser = await puppeteer.launch({
    headless: true,
  });

  const page = await browser.newPage();
  const books = [];

  for (let pageNo = 1; pageNo <= MAX_PAGES; pageNo++) {
    const pageUrl =
      pageNo === 1
        ? BASE_URL
        : `${BASE_URL}catalogue/page-${pageNo}.html`;

    console.log(`Opening: ${pageUrl}`);

    await page.goto(pageUrl, {
      waitUntil: "networkidle2",
    });

    const pageBooks = await page.$$eval(
      "article.product_pod",
      (elements) => {
        return elements.map((book) => {
          const anchor = book.querySelector("h3 a");
          const image = book.querySelector("img");

          const title = anchor?.getAttribute("title") || "";
          const price =
            book.querySelector(".price_color")?.textContent.trim() || "";
          const availability =
            book.querySelector(".availability")?.textContent.trim() || "";

          const href = anchor?.getAttribute("href") || "";
          const src = image?.getAttribute("src") || "";

          return {
            Title: title,
            Price: price,
            Availability: availability,
            Book_URL: href,
            Image_URL: src,
          };
        });
      }
    );

    // Convert relative URLs to absolute URLs
    for (const book of pageBooks) {
      book.Book_URL = new URL(book.Book_URL, pageUrl).href;
      book.Image_URL = new URL(book.Image_URL, pageUrl).href;
    }

    books.push(...pageBooks);
  }

  await browser.close();

  // Remove duplicates
  const uniqueBooks = Array.from(
    new Map(books.map((b) => [b.Book_URL, b])).values()
  );

  // Create output directory
  if (!fs.existsSync("output")) {
    fs.mkdirSync("output");
  }

  // -------------------------
  // Save JSON
  // -------------------------
  fs.writeFileSync(
    "output/puppeteer_books.json",
    JSON.stringify(uniqueBooks, null, 4),
    "utf8"
  );

  // -------------------------
  // Save CSV
  // -------------------------
  const headers = [
    "Title",
    "Price",
    "Availability",
    "Book_URL",
    "Image_URL",
  ];

  const csvRows = [headers.join(",")];

  uniqueBooks.forEach((book) => {
    csvRows.push(
      [
        `"${book.Title.replace(/"/g, '""')}"`,
        `"${book.Price}"`,
        `"${book.Availability}"`,
        `"${book.Book_URL}"`,
        `"${book.Image_URL}"`,
      ].join(",")
    );
  });

  fs.writeFileSync(
    "output/puppeteer_books.csv",
    csvRows.join("\n"),
    "utf8"
  );

  // -------------------------
  // Save XLSX
  // -------------------------
  const worksheet = XLSX.utils.json_to_sheet(uniqueBooks);
  const workbook = XLSX.utils.book_new();

  XLSX.utils.book_append_sheet(
    workbook,
    worksheet,
    "Books"
  );

  XLSX.writeFile(
    workbook,
    "output/puppeteer_books.xlsx"
  );

  console.log("\n✅ Scraping completed successfully!");
  console.log(`Total Books Collected: ${uniqueBooks.length}`);
  console.log("Generated:");
  console.log("- output/puppeteer_books.json");
  console.log("- output/puppeteer_books.csv");
  console.log("- output/puppeteer_books.xlsx");
})();