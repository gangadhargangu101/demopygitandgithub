import pytest
from selenium import webdriver

@pytest.fixture(params=["chrome", "firefox", "edge"])
def init_driver(request):
    browser = request.param

    if browser == "chrome":
        driver = webdriver.Chrome()

    elif browser == "firefox":
        driver = webdriver.Firefox()

    elif browser == "edge":
        driver = webdriver.Edge()

    driver.maximize_window()
    yield driver
    driver.quit()


def test_cross_browser(init_driver):
    driver = init_driver
    driver.get("https://www.google.com")
    assert "Google" in driver.title
