import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize("user,pwd",[("standard_user","secret_sauce"),("locked_out_user","secret_sauce")])
def test_login(driver, user, pwd):
    page=LoginPage(driver)
    page.open()
    page.login(user,pwd)
    assert "inventory" in driver.current_url
