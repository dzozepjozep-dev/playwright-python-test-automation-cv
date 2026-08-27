from playwright.sync_api import expect


def test_user_can_add_product_to_cart(
    login_page,
    inventory_page
):
    login_page.open()
    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    expect(inventory_page.page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.open_cart()

    expect(inventory_page.page).to_have_url(
        "https://www.saucedemo.com/cart.html"
    )

def test_user_can_remove_product_from_cart(
    login_page,
    inventory_page,
    cart_page
):
    login_page.open()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory_page.open_cart()

    cart_page.should_contain_product(
        "Sauce Labs Backpack"
    )

    cart_page.remove_product(
        "Sauce Labs Backpack"
    )

    cart_page.should_be_empty()


def test_removed_product_is_not_present_in_cart(
    login_page,
    inventory_page,
    cart_page
):
    login_page.open()
    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    inventory_page.open_cart()

    cart_page.remove_product(
        "Sauce Labs Backpack"
    )

    cart_page.should_be_empty()