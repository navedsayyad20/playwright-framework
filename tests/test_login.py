import pytest
from pages.login_page import LoginPage
from utils.data import login_data

@pytest.mark.parametrize("username,password", login_data)
def test_login(page, username, password):
    login_page = LoginPage(page)
    login_page.login(username, password)

    if username == "standard_user":
        assert "inventory" in page.url
    elif username == "locked_out_user":
        assert "locked out" in login_page.get_error_message().lower()
    else:
        assert "epic sadface" in login_page.get_error_message().lower()