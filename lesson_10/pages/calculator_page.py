from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    URL: str = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"

    DELAY_INPUT: tuple[str, str] = (By.CSS_SELECTOR, "#delay")
    SCREEN: tuple[str, str] = (By.CLASS_NAME, "screen")

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver

    def open(self) -> None:
        """Открывает страницу калькулятора."""
        self.driver.get(self.URL)

    def set_delay(self, seconds: int | str) -> None:
        """Очищает поле задержки и вводит указанное количество секунд."""
        delay_field = self.driver.find_element(*self.DELAY_INPUT)
        delay_field.clear()
        delay_field.send_keys(str(seconds))

    def click_button(self, button_text: str) -> None:
        """Нажимает на любую кнопку калькулятора по её тексту (цифры, операторы, '=')."""
        locator: tuple[str, str] = (By.XPATH, f"//span[text()='{button_text}']")
        self.driver.find_element(*locator).click()

    def get_result(self, expected_text: str | int, timeout: float = 50) -> str:
        """Ожидает появления ожидаемого текста на экране и возвращает текущее значение."""
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.text_to_be_present_in_element(self.SCREEN, str(expected_text)))
        return self.driver.find_element(*self.SCREEN).text
