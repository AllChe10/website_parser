from playwright.sync_api import Page, expect, Locator
import re


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.cards: Locator = page.locator("article.product_pod")

    def open(self, URL: str) -> None:
        self.page.goto(URL)

    def check_current_url(self, expected_url: str) -> None:
        expect(self.page).to_have_url(expected_url)

    def check_total_books(self, expected) -> None:
        expect(self.cards).to_have_count(expected)


class MainPage(BasePage):
    URL = "https://books.toscrape.com/"

    def __init__(self, page: Page):
        super().__init__(page)
        self.travel_button = page.get_by_role("link", name="Travel")
        self.next_page_link = page.locator("li.next a")
        self.header = page.locator("div.page-header.action")
        self.first_card: Locator = self.cards.first
        self.first_book_link: Locator = self.first_card.locator("h3 a")

    def open_page(self) -> "MainPage":
        super().open(self.URL)
        return self

    def go_to_travel(self) -> TravelPage:
        self.travel_button.click()
        return TravelPage(self.page)

    def check_title(self) -> None:
        expect(self.page).to_have_title(re.compile(r"Books to Scrape"))

    def check_headers(self):
        expect(self.header).to_have_text("All products")

    def go_to_next_page(self):
        self.next_page_link.click()
        return NextPage(self.page)

    def check_first_name(self, expected):
        expect(self.first_book_link).to_have_attribute("title", expected)


class TravelPage(BasePage):
    URL = "https://books.toscrape.com/catalogue/category/books/travel_2/index.html"

    def __init__(self, page: Page):
        super().__init__(page)
        self.header_locator: Locator = page.get_by_role(
            "heading", name="Travel", level=1
        )
        self.first_card: Locator = self.cards.first
        self.first_book_link: Locator = self.first_card.locator("h3 a")
        self.first_price_book: Locator = self.first_card.locator("p.price_color")
        self.first_book_stock: Locator = self.first_card.locator(
            "p.instock.availability"
        )

    def open_page(self) -> "TravelPage":
        super().open(self.URL)
        return self

    def check_opened(self) -> None:
        self.check_current_url(self.URL)
        expect(self.header_locator).to_be_visible()
        expect(self.header_locator).to_have_text("Travel")

    def check_first_book(self) -> None:
        expect(self.first_book_link).to_have_text("It's Only the Himalayas")
        expect(self.first_price_book).to_have_text("£45.17")
        expect(self.first_book_stock).to_contain_text("In stock")

    def check_no_next_button(self) -> None:
        expect(self.page.locator("li.next")).to_have_count(0)

    def click_first_book(self) -> ProductPage:
        self.first_book_link.click()
        return ProductPage(self.page)


class ProductPage(BasePage):
    URL = "https://books.toscrape.com/catalogue/its-only-the-himalayas_981/index.html"

    def __init__(self, page: Page):
        super().__init__(page)
        self.title: Locator = page.locator("div.product_main h1")
        self.price: Locator = page.locator("p.price_color").first
        self.availability: Locator = page.locator("p.instock.availability").first
        self.breadcrumbs: Locator = page.locator("ul.breadcrumb li")

    def check_opened(self) -> None:
        self.check_current_url(self.URL)
        expect(self.title).to_be_visible()

    def check_title(self, expected: str) -> None:
        expect(self.title).to_have_text(expected)

    def check_price(self) -> None:
        expect(self.price).to_have_text("£45.17")

    def check_in_stock(self) -> None:
        expect(self.availability).to_contain_text("In stock")

    def check_breadcrumbs(self, expected: list[str]) -> None:
        expect(self.breadcrumbs).to_have_text(expected)


class NextPage(MainPage):
    URL = "https://books.toscrape.com/catalogue/page-2.html"

    def __init__(self, page: Page):
        super().__init__(page)
