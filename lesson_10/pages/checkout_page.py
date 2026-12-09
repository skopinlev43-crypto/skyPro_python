from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CheckoutPage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.first_name_input: tuple[str, str] = (By.ID, "first-name")
        self.last_name_input: tuple[str, str] = (By.ID, "last-name")
        self.postal_code_input: tuple[str, str] = (By.ID, "postal-code")
        self.continue_button: tuple[str, str] = (By.ID, "continue")
        self.total_label: tuple[str, str] = (By.CLASS_NAME, "summary_total_label")

    def fill_customer_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        self.driver.find_element(*self.first_name_input).send_keys(first_name)
        self.driver.find_element(*self.last_name_input).send_keys(last_name)
        self.driver.find_element(*self.postal_code_input).send_keys(postal_code)

    def click_continue(self) -> None:
        self.driver.find_element(*self.continue_button).click()

    def get_total_text(self) -> str:
        return self.driver.find_element(*self.total_label).text
