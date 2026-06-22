import scrapy
from urllib.parse import urljoin


class BooksSpider(scrapy.Spider):
    name = "books"

    allowed_domains = ["books.toscrape.com"]

    start_urls = [
        "https://books.toscrape.com/"
    ]

    MAX_PAGES = 5
    current_page = 1

    def parse(self, response):

        books = response.css("article.product_pod")

        for book in books:

            title = book.css("h3 a::attr(title)").get()

            price = book.css(".price_color::text").get()

            availability = (
                "".join(
                    book.css(".availability::text").getall()
                )
                .strip()
            )

            href = book.css("h3 a::attr(href)").get()

            image = book.css("img::attr(src)").get()

            yield {
                "Title": title,
                "Price": price,
                "Availability": availability,
                "Book_URL": urljoin(response.url, href),
                "Image_URL": urljoin(response.url, image),
            }

        self.current_page += 1

        if self.current_page <= self.MAX_PAGES:

            next_page = (
                f"https://books.toscrape.com/catalogue/page-{self.current_page}.html"
            )

            yield response.follow(
                next_page,
                callback=self.parse
            )