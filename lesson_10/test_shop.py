import allure
import pytest
from selenium import webdriver

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def driver():
    browser = webdriver.Firefox()
    browser.implicitly_wait(10)
    yield browser
    if browser.service.process:
        browser.quit()


@allure.title("Оформление заказа в SauceDemo и проверка итоговой суммы")
@allure.description(
    "Авторизация под standard_user, добавление трёх товаров в корзину, "
    "проверка состава корзины и сверка итоговой стоимости заказа ($58.29)."
)
@allure.feature("Оформление заказа")
@allure.severity(allure.severity_level.CRITICAL)
def test_saucedemo_checkout(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    with allure.step("Открыть сайт магазина"):
        login_page.open()

    with allure.step("Авторизоваться как пользователь standard_user"):
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить в корзину Backpack, Bolt T-Shirt и Onesie"):
        inventory_page.add_backpack()
        inventory_page.add_bolt_tshirt()
        inventory_page.add_onesie()

    with allure.step("Перейти в корзину"):
        inventory_page.go_to_cart()

    with allure.step("Проверить, что в корзине находятся все 3 выбранных товара"):
        items_in_cart = cart_page.get_cart_items_names()
        expected_items = [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie",
        ]
        assert items_in_cart == expected_items, (
            f"Ожидались товары {expected_items}, но в корзине {items_in_cart}"
        )

    with allure.step("Нажать кнопку Checkout"):
        cart_page.click_checkout()

    with allure.step("Заполнить форму покупателя и нажать Continue"):
        checkout_page.fill_customer_info("Иван", "Иванов", "123456")
        checkout_page.click_continue()

    with allure.step("Прочитать итоговую стоимость (Total)"):
        total_text = checkout_page.get_total_text()

    with allure.step("Закрыть браузер"):
        driver.quit()

    with allure.step("Проверить, что итоговая сумма равна $58.29"):
        assert "Total: $58.29" in total_text, (
            f"Ожидалось $58.29, но получили: {total_text}"
        )
