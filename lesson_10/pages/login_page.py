from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class LoginPage:
    URL: str = "https://www.saucedemo.com/"

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.username_input: tuple[str, str] = (By.ID, "user-name")
        self.password_input: tuple[str, str] = (By.ID, "password")
        self.login_button: tuple[str, str] = (By.ID, "login-button")

    def open(self) -> None:
        self.driver.get(self.URL)

    def enter_username(self, username: str) -> None:
        self.driver.find_element(*self.username_input).send_keys(username)

    def enter_password(self, password: str) -> None:
        self.driver.find_element(*self.password_input).send_keys(password)

    def click_login(self) -> None:
        self.driver.find_element(*self.login_button).click()

    def login(self, username: str, password: str) -> None:
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
