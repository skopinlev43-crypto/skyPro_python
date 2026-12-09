from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class InventoryPage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.backpack_add_btn: tuple[str, str] = (
            By.ID,
            "add-to-cart-sauce-labs-backpack",
        )
        self.bolt_tshirt_add_btn: tuple[str, str] = (
            By.ID,
            "add-to-cart-sauce-labs-bolt-t-shirt",
        )
        self.onesie_add_btn: tuple[str, str] = (
            By.ID,
            "add-to-cart-sauce-labs-onesie",
        )
        self.cart_link: tuple[str, str] = (
            By.CLASS_NAME,
            "shopping_cart_link",
        )

    def add_backpack(self) -> None:
        self.driver.find_element(*self.backpack_add_btn).click()

    def add_bolt_tshirt(self) -> None:
        self.driver.find_element(*self.bolt_tshirt_add_btn).click()

    def add_onesie(self) -> None:
        self.driver.find_element(*self.onesie_add_btn).click()

    def go_to_cart(self) -> None:
        self.driver.find_element(*self.cart_link).click()
