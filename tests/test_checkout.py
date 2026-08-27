from playwright.sync_api import expect


def test_user_can_complete_checkout(
    login_page,
    inventory_page,
    cart_page,
    checkout_page
):
    # Login
    login_page.open()
    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    # Add product
    inventory_page.add_product_to_cart(
        "Sauce Labs Backpack"
    )

    # Open cart
    inventory_page.open_cart()

    expect(inventory_page.page).to_have_url(
        "https://www.saucedemo.com/cart.html"
    )

    # Checkout
    cart_page.checkout()

    # Customer data
    checkout_page.fill_customer_data(
        "Emil",
        "Tester",
        "00-001"
    )

    checkout_page.continue_to_overview()

    # Finish order
    checkout_page.finish_order()

    # Verify order completed
    expect(
        checkout_page.complete_header
    ).to_be_visible()