from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CartPage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.cart_items: tuple[str, str] = (By.CLASS_NAME, "inventory_item_name")
        self.checkout_button: tuple[str, str] = (By.ID, "checkout")

    def get_cart_items_names(self) -> list[str]:
        elements = self.driver.find_elements(*self.cart_items)
        return [element.text for element in elements]

    def click_checkout(self) -> None:
        self.driver.find_element(*self.checkout_button).click()
