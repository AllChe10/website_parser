import pytest
from pages.pages import MainPage, NextPage
from playwright.sync_api import Page


def test_main_page_title(main_page):
    main_page.open_page()
    main_page.check_title()


def test_click_travel(main_page):
    main_page.open_page()
    travel_page = main_page.go_to_travel()
    travel_page.check_opened()


def test_travel_page(main_page):
    main_page.open_page()
    travel_page = main_page.go_to_travel()
    travel_page.check_total_books(11)
    travel_page.check_first_book()
    travel_page.check_no_next_button()


def test_open_first_book_from_travel(main_page):
    main_page.open_page()
    travel_page = main_page.go_to_travel()
    travel_page.check_opened()
    product_page = travel_page.click_first_book()
    product_page.check_opened()
    product_page.check_title("It's Only the Himalayas")
    product_page.check_price()
    product_page.check_in_stock()
    product_page.check_breadcrumbs(
        [
            "Home",
            "Books",
            "Travel",
            "It's Only the Himalayas",
        ]
    )


def test_next_page(main_page):
    main_page.open_page()
    main_page.check_headers()
    main_page.check_first_name("A Light in the Attic")
    main_page.check_total_books(20)
    next_page = main_page.go_to_next_page()
    next_page.check_headers()
    next_page.check_total_books(20)
    next_page.check_first_name("In Her Wake")


@pytest.mark.parametrize(
    "class_obj, first_name, count_books",
    [(MainPage, "A Light in the Attic", 20), (NextPage, "In Her Wake", 20)],
)
def test_catalogue_first_book(page: Page, class_obj, first_name, count_books):
    catalogue_page = class_obj(page)
    catalogue_page.open_page()
    catalogue_page.check_total_books(count_books)
    catalogue_page.check_first_name(first_name)
