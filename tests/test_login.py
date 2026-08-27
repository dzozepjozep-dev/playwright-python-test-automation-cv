import pytest
from playwright.sync_api import expect

from test_data.login_data import INVALID_LOGIN_DATA


def test_user_can_login(login_page):
    login_page.open()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    expect(login_page.page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )


@pytest.mark.parametrize(
    "username, password, expected_error",
    INVALID_LOGIN_DATA,
)
def test_user_cannot_login_with_invalid_credentials(
    login_page,
    username,
    password,
    expected_error,
):
    login_page.open()

    login_page.login(
        username,
        password
    )

    expect(
        login_page.error_message
    ).to_contain_text(expected_error)