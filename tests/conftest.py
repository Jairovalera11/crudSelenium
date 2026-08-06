import pytest
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():

    options = Options()

    # Ejecutar Chrome normalmente
    # options.add_argument("--headless")

    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    rep = outcome.get_result()

    if rep.when == "call":

        driver = item.funcargs.get("driver")

        if driver:

            os.makedirs("tests/screenshots", exist_ok=True)

            driver.save_screenshot(
                f"tests/screenshots/{item.name}.png"
            )