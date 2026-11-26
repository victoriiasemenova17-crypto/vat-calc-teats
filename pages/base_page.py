from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def _find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def _find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def _type(self, locator, value):
        field = self._find_visible(locator)
        field.clear()
        if value != "":
            field.send_keys(str(value))

    def _click(self, locator):
        element = self._find_clickable(locator)
        element.click()

    def _get_value(self, locator) -> str:
        field = self._find_visible(locator)
        return (field.get_attribute("value") or "").strip()

    def _is_visible(self, locator, timeout: int = 3) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
