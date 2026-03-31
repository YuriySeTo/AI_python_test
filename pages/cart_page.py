from playwright.sync_api import Page
import allure
from pages.base_page import BasePage
from utils.logger import get_logger

# Получаем логгер для текущего модуля
log = get_logger(__name__)


class CartPage(BasePage):
    """
    Page Object для страницы корзины.
    """

    def __init__(self, page: Page):
        """
        Конструктор для CartPage.
        :param page: Экземпляр Playwright Page.
        """
        super().__init__(page)
        # Локаторы
        self.checkout_button = page.locator("#checkout")
        self.cart_items = page.locator(".cart_item")

    @allure.step("Удалить товар '{item_name}' из корзины")
    def remove_item(self, item_name: str):
        """
        Удаляет указанный товар из корзины.
        :param item_name: Название товара для удаления.
        """
        log.info(f"Удаление товара '{item_name}' из корзины.")
        item_selector = f"//div[@class='inventory_item_name' and text()='{item_name}']/ancestor::div[@class='cart_item']//button[text()='Remove']"
        self.page.locator(item_selector).click()

    @allure.step("Перейти к оформлению заказа")
    def go_to_checkout(self):
        """
        Нажимает кнопку 'checkout' для продолжения покупки.
        """
        log.info("Переход к оформлению заказа.")
        self.checkout_button.click()

    @allure.step("Получить количество товаров в корзине")
    def get_cart_items_count(self) -> int:
        """
        Подсчитывает количество товаров в корзине.
        :return: Количество найденных элементов в корзине.
        """
        log.info("Получение количества товаров в корзине.")
        return self.cart_items.count()
