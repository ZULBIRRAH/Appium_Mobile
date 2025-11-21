from pages.login_page import LoginPage

def test_valid_login(driver):
    login = LoginPage(driver)
    login.enter_username("validUser")
    login.enter_password("validPass123")
    login.click_login()
    assert "home" in driver.current_activity.lower()

def test_invalid_login(driver):
    login = LoginPage(driver)
    login.enter_username("wrongUser")
    login.enter_password("wrongPass")
    login.click_login()
    assert login.get_error_message() == "Invalid login credentials"
