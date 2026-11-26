import json
from pathlib import Path
import pytest

from pages.vat_calculator_page import VatCalculatorPage
from utils.driver_factory import create_driver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Браузер для запуска тестов: chrome или firefox",
    )


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    web_driver = create_driver(browser)
    yield web_driver
    web_driver.quit()


@pytest.fixture
def vat_page(driver):
    return VatCalculatorPage(driver).open()


@pytest.fixture(scope="session")
def valid_vat_cases():
    data_path = Path(__file__).parent / "data" / "vat_cases.json"
    with data_path.open(encoding="utf-8") as f:
        return json.load(f)
