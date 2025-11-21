import pytest
from appium import webdriver

@pytest.fixture
def driver():
    desired_caps = {
        "platformName": "Android",
        "deviceName": "Android Emulator",
        "automationName": "UiAutomator2",
        "appPackage": "com.myapp",
        "appActivity": "com.myapp.MainActivity",
        "noReset": True
    }

    driver = webdriver.Remote("http://127.0.0.1:4723/wd/hub", desired_caps)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()
