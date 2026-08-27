from playwright.sync_api import Page, expect


class CartPage:

    def __init__(self, page: Page):
        self.page = page

        self.cart_items = page.locator(".cart_item")

        self.checkout_button = page.get_by_role(
            "button",
            name="Checkout"
        )

    def should_contain_product(self, product_name: str):
        expect(
            self.cart_items
        ).to_contain_text(product_name)

    def remove_product(self, product_name: str):
        product = self.cart_items.filter(
            has_text=product_name
        )

        product.get_by_role(
            "button",
            name="Remove"
        ).click()

    def should_be_empty(self):
        expect(self.cart_items).to_have_count(0)

    def checkout(self):
        self.checkout_button.click()