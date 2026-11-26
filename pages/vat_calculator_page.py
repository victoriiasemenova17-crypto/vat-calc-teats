import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class VatCalculatorPage(BasePage):

    URL = "https://www.calculator.net/vat-calculator.html"

    VAT_RATE_INPUT = (By.NAME, "taxrate")
    NET_PRICE_INPUT = (By.NAME, "beforetax")
    GROSS_PRICE_INPUT = (By.NAME, "finalprice")
    TAX_AMOUNT_INPUT = (By.NAME, "taxamount")
    CALCULATE_BUTTON = (By.CSS_SELECTOR, "input[type='submit'][value='Calculate']")
    CLEAR_BUTTON = (By.CSS_SELECTOR, "input[type='button'][value='Clear']")
    RESULT_HEADER = (By.CSS_SELECTOR, "h2.h2result")
    RESULT_BLOCK = (By.CSS_SELECTOR, "div.bigtext, table.cinfoT, p.verybigtext")
    RESULT_CONTAINER = (By.ID, "content")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "font[color='red'], div.panel2 font, p font[color='red']")
    COOKIE_ACCEPT_BUTTON = (By.CSS_SELECTOR, "button.fc-cta-consent, #accept-choices")

    def open(self):
        self.driver.get(self.URL)
        self._find_visible(self.VAT_RATE_INPUT)
        self._dismiss_cookie_banner_if_present()
        return self

    def _dismiss_cookie_banner_if_present(self):
        if self._is_visible(self.COOKIE_ACCEPT_BUTTON, timeout=2):
            self._click(self.COOKIE_ACCEPT_BUTTON)

    def enter_vat_rate(self, value):
        self._type(self.VAT_RATE_INPUT, value)
        return self

    def enter_net_price(self, value):
        self._type(self.NET_PRICE_INPUT, value)
        return self

    def enter_gross_price(self, value):
        self._type(self.GROSS_PRICE_INPUT, value)
        return self

    def enter_tax_amount(self, value):
        self._type(self.TAX_AMOUNT_INPUT, value)
        return self

    def clear_all_fields(self):
        self._type(self.VAT_RATE_INPUT, "")
        self._type(self.NET_PRICE_INPUT, "")
        self._type(self.GROSS_PRICE_INPUT, "")
        self._type(self.TAX_AMOUNT_INPUT, "")
        return self

    def click_calculate(self):
        self._click(self.CALCULATE_BUTTON)
        self.wait.until(
            lambda d: self._is_visible(self.RESULT_HEADER, timeout=1)
            or self._is_visible(self.ERROR_MESSAGE, timeout=1)
        )
        return self

    def click_clear(self):
        self._click(self.CLEAR_BUTTON)
        return self

    def get_vat_rate_value(self) -> str:
        return self._get_value(self.VAT_RATE_INPUT)

    def get_net_price_value(self) -> str:
        return self._get_value(self.NET_PRICE_INPUT)

    def get_gross_price_value(self) -> str:
        return self._get_value(self.GROSS_PRICE_INPUT)

    def get_tax_amount_value(self) -> str:
        return self._get_value(self.TAX_AMOUNT_INPUT)

    def is_result_displayed(self) -> bool:
        return self._is_visible(self.RESULT_HEADER, timeout=3)

    def is_error_displayed(self) -> bool:
        return self._is_visible(self.ERROR_MESSAGE, timeout=3)

    def get_error_text(self) -> str:
        el = self._find_visible(self.ERROR_MESSAGE)
        return el.text.strip()

    def get_result_section_text(self) -> str:
        self.wait.until(EC.visibility_of_element_located(self.RESULT_HEADER))
        container = self._find_visible(self.RESULT_CONTAINER)
        return container.text

    def get_parsed_gross_price(self) -> str:
        text = self.get_result_section_text()
        match = re.search(r"Gross\s*price[:\s]*\$?([\d,]+\.?\d*)", text, re.IGNORECASE)
        if match:
            return match.group(1).replace(",", "")
        return ""

    def get_parsed_tax_amount(self) -> str:
        text = self.get_result_section_text()
        match = re.search(r"Tax\s*amount[:\s]*\$?([\d,]+\.?\d*)", text, re.IGNORECASE)
        if match:
            return match.group(1).replace(",", "")
        return ""

    def get_parsed_net_price(self) -> str:
        text = self.get_result_section_text()
        match = re.search(r"Net\s*price[:\s]*\$?([\d,]+\.?\d*)", text, re.IGNORECASE)
        if match:
            return match.group(1).replace(",", "")
        return ""
