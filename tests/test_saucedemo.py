from playwright.sync_api import Page, expect
import pytest
import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_pages import CheckoutStepOnePage, CheckoutStepTwoPage, CheckoutCompletePage

# Константы для названий товаров, чтобы избежать "магических строк"
ITEM_ONE = "Sauce Labs Backpack"
ITEM_TWO = "Sauce Labs Bike Light"


@pytest.mark.usefixtures("standard_user")
@allure.feature("E2E Тесты для SauceDemo")
class TestSauceDemo:
    """
    Этот класс содержит end-to-end тесты для сайта SauceDemo.
    """

    @allure.story("Функциональность входа")
    @allure.title("Тест успешного входа в систему")
    @allure.description("Проверка, что стандартный пользователь может успешно войти в систему.")
    def test_successful_login(self, page: Page, standard_user):
        """
        Тестовый случай для успешного входа стандартного пользователя.
        """
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        with allure.step("Открыть страницу входа и выполнить вход"):
            login_page.open()
            login_page.login(standard_user[0], standard_user[1])

        with allure.step("Проверить, что пользователь перенаправлен на страницу каталога"):
            assert inventory_page.is_loaded(), "Страница каталога не загрузилась после входа."

    @allure.story("Функциональность входа")
    @allure.title("Тест входа заблокированного пользователя")
    @allure.description("Проверка, что заблокированный пользователь не может войти и видит сообщение об ошибке.")
    def test_locked_out_user_login(self, page: Page, locked_out_user):
        """
        Тестовый случай для неудачной попытки входа заблокированного пользователя.
        """
        login_page = LoginPage(page)

        with allure.step("Открыть страницу входа и попытаться войти заблокированным пользователем"):
            login_page.open()
            login_page.login(locked_out_user[0], locked_out_user[1])

        with allure.step("Проверить, что отображается правильное сообщение об ошибке"):
            expected_error = "Epic sadface: Sorry, this user has been locked out."
            assert login_page.get_error_message() == expected_error, "Сообщение об ошибке для заблокированного пользователя неверное."

    @allure.story("Управление корзиной")
    @allure.title("Тест добавления одного товара в корзину")
    @allure.description("Проверка, что товар можно добавить в корзину и счетчик на иконке обновляется.")
    def test_add_single_item_to_cart(self, page: Page, standard_user):
        """
        Тестовый случай для добавления одного товара в корзину.
        """
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        with allure.step("Войти в систему и перейти в каталог"):
            login_page.open()
            login_page.login(standard_user[0], standard_user[1])
            assert inventory_page.is_loaded()

        with allure.step(f"Добавить '{ITEM_ONE}' в корзину"):
            inventory_page.add_item_to_cart(ITEM_ONE)

        with allure.step("Проверить, что счетчик корзины равен 1"):
            assert inventory_page.get_cart_badge_count() == 1, "Счетчик корзины не обновился до 1."

    @allure.story("Управление корзиной")
    @allure.title("Тест добавления нескольких товаров в корзину")
    @allure.description("Проверка, что можно добавить несколько товаров, и счетчик отражает общее количество.")
    def test_add_multiple_items_to_cart(self, page: Page, standard_user):
        """
        Тестовый случай для добавления нескольких товаров в корзину.
        """
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        with allure.step("Войти в систему и перейти в каталог"):
            login_page.open()
            login_page.login(standard_user[0], standard_user[1])
            assert inventory_page.is_loaded()

        with allure.step(f"Добавить '{ITEM_ONE}' в корзину"):
            inventory_page.add_item_to_cart(ITEM_ONE)

        with allure.step(f"Добавить '{ITEM_TWO}' в корзину"):
            inventory_page.add_item_to_cart(ITEM_TWO)

        with allure.step("Проверить, что счетчик корзины равен 2"):
            assert inventory_page.get_cart_badge_count() == 2, "Счетчик корзины не обновился до 2."

    @allure.story("Управление корзиной")
    @allure.title("Тест удаления товара из корзины на странице каталога")
    @allure.description("Проверка, что товар можно удалить из корзины прямо со страницы каталога.")
    def test_remove_item_from_cart_on_inventory_page(self, page: Page, standard_user):
        """
        Тестовый случай для удаления товара из корзины на странице каталога.
        """
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        with allure.step("Войти, добавить товар в корзину"):
            login_page.open()
            login_page.login(standard_user[0], standard_user[1])
            inventory_page.add_item_to_cart(ITEM_ONE)
            assert inventory_page.get_cart_badge_count() == 1

        with allure.step(f"Удалить '{ITEM_ONE}' из корзины"):
            inventory_page.remove_item_from_cart(ITEM_ONE)

        with allure.step("Проверить, что счетчик корзины равен 0"):
            assert inventory_page.get_cart_badge_count() == 0, "Иконка корзины не была удалена или счетчик неверный."

    @allure.story("Управление корзиной")
    @allure.title("Тест удаления товара на странице корзины")
    @allure.description("Проверка, что товар можно удалить со страницы самой корзины.")
    def test_remove_item_from_cart_on_cart_page(self, page: Page, standard_user):
        """
        Тестовый случай для удаления товара на странице корзины.
        """
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)
        cart_page = CartPage(page)

        with allure.step("Войти, добавить товар и перейти в корзину"):
            login_page.open()
            login_page.login(standard_user[0], standard_user[1])
            inventory_page.add_item_to_cart(ITEM_ONE)
            inventory_page.go_to_cart()
            assert cart_page.get_cart_items_count() == 1

        with allure.step(f"Удалить '{ITEM_ONE}' из корзины"):
            cart_page.remove_item(ITEM_ONE)

        with allure.step("Проверить, что корзина пуста"):
            assert cart_page.get_cart_items_count() == 0, "Товар не был удален со страницы корзины."

    @allure.story("Процесс оформления заказа")
    @allure.title("Тест полного цикла покупки товара")
    @allure.description("Проверка полного сквозного сценария покупки товара.")
    def test_full_purchase_workflow(self, page: Page, standard_user, checkout_info):
        """
        Тестовый случай для полного цикла покупки.
        """
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)
        cart_page = CartPage(page)
        checkout_one = CheckoutStepOnePage(page)
        checkout_two = CheckoutStepTwoPage(page)
        checkout_complete = CheckoutCompletePage(page)

        with allure.step("Войти и добавить товар в корзину"):
            login_page.open()
            login_page.login(standard_user[0], standard_user[1])
            inventory_page.add_item_to_cart(ITEM_ONE)

        with allure.step("Перейти в корзину и начать оформление заказа"):
            inventory_page.go_to_cart()
            cart_page.go_to_checkout()

        with allure.step("Заполнить информацию о пользователе и продолжить"):
            checkout_one.fill_user_info(checkout_info[0], checkout_info[1], checkout_info[2])

        with allure.step("Завершить оформление заказа"):
            checkout_two.finish_checkout()

        with allure.step("Проверить сообщение о завершении заказа"):
            expected_message = "Thank you for your order!"
            assert checkout_complete.get_complete_message() == expected_message, "Сообщение о завершении заказа неверное."

    @allure.story("Функциональность входа")
    @allure.title("Тест выхода пользователя из системы")
    @allure.description("Проверка, что пользователь может успешно выйти из системы.")
    def test_logout(self, page: Page, standard_user):
        """
        Тестовый случай для выхода из приложения.
        """
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        with allure.step("Войти в приложение"):
            login_page.open()
            login_page.login(standard_user[0], standard_user[1])
            assert inventory_page.is_loaded()

        with allure.step("Выполнить выход"):
            inventory_page.logout()

        with allure.step("Проверить, что пользователь перенаправлен на страницу входа"):
            expect(login_page.login_button).to_be_visible()
            assert "https://www.saucedemo.com/" in page.url
