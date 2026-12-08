import allure
import pytest
from selenium import webdriver
from pages.calculator_page import CalculatorPage


@pytest.fixture
def driver():
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=chrome_options)

    yield driver

    driver.quit()


@allure.title("Сложение чисел в калькуляторе с задержкой 45 секунд")
@allure.description(
    "Открывает калькулятор, задаёт задержку 45 секунд, вычисляет 7 + 8 "
    "и проверяет отображение результата 15 в пределах таймаута 50 секунд."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_calculator(driver):
    calculator = CalculatorPage(driver)

    with allure.step("Открыть страницу калькулятора"):
        calculator.open()

    with allure.step("Ввести значение 45 в поле задержки"):
        calculator.set_delay(45)

    with allure.step("Нажать кнопки: 7, +, 8, ="):
        calculator.click_button("7")
        calculator.click_button("+")
        calculator.click_button("8")
        calculator.click_button("=")

    with allure.step("Проверить, что результат равен '15' (таймаут 50 сек)"):
        result = calculator.get_result(expected_text="15", timeout=50)
        assert result == "15", f"Ожидался результат '15', но на экране: '{result}'"
