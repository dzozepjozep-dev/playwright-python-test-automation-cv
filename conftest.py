import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage


@pytest.fixture
def login_page(page: Page):
    return LoginPage(page)


@pytest.fixture
def inventory_page(page: Page):
    return InventoryPage(page)


@pytest.fixture
def checkout_page(page: Page):
    return CheckoutPage(page)

@pytest.fixture
def cart_page(page: Page):
    return CartPage(page)