from playwright.sync_api import Page, Locator
import allure
from pages.base_page import BasePage
from utils.logger import get_logger

# Получаем логгер для текущего модуля
log = get_logger(__name__)


class InventoryPage(BasePage):
    """
    Page Object для страницы каталога товаров.
    """

    def __init__(self, page: Page):
        """
        Конструктор для InventoryPage.
        :param page: Экземпляр Playwright Page.
        """
        super().__init__(page)
        # Локаторы
        self.inventory_container = page.locator("#inventory_container")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("#logout_sidebar_link")

    @allure.step("Проверить, загружена ли страница каталога")
    def is_loaded(self) -> bool:
        """
        Проверяет, видим ли контейнер с товарами, что указывает на загрузку страницы.
        :return: True, если страница загружена, иначе False.
        """
        log.info("Проверка загрузки страницы каталога.")
        return self.inventory_container.is_visible()

    @allure.step("Добавить товар '{item_name}' в корзину")
    def add_item_to_cart(self, item_name: str):
        """
        Добавляет указанный товар в корзину по его имени.
        :param item_name: Название товара для добавления.
        """
        log.info(f"Добавление товара '{item_name}' в корзину.")
        # Селектор сложный, поэтому мы строим его динамически.
        # Он находит товар по имени, а затем кнопку "Add to cart" внутри него.
        item_selector = f"//div[@class='inventory_item_name' and text()='{item_name}']/ancestor::div[@class='inventory_item']//button[text()='Add to cart']"
        self.page.locator(item_selector).click()

    @allure.step("Удалить товар '{item_name}' из корзины")
    def remove_item_from_cart(self, item_name: str):
        """
        Удаляет указанный товар из корзины прямо со страницы каталога.
        :param item_name: Название товара для удаления.
        """
        log.info(f"Удаление товара '{item_name}' из корзины на странице каталога.")
        # Этот селектор похож, но находит кнопку "Remove".
        item_selector = f"//div[@class='inventory_item_name' and text()='{item_name}']/ancestor::div[@class='inventory_item']//button[text()='Remove']"
        self.page.locator(item_selector).click()

    @allure.step("Получить количество товаров на иконке корзины")
    def get_cart_badge_count(self) -> int:
        """
        Получает число, отображаемое на иконке корзины.
        :return: Количество товаров в корзине в виде целого числа. Возвращает 0, если иконка не видна.
        """
        log.info("Получение количества товаров на иконке корзины.")
        if self.cart_badge.is_visible():
            return int(self.cart_badge.text_content())
        return 0

    @allure.step("Перейти на страницу корзины")
    def go_to_cart(self):
        """
        Нажимает на иконку корзины для перехода на страницу корзины.
        """
        log.info("Переход на страницу корзины.")
        self.cart_link.click()

    @allure.step("Выйти из приложения")
    def logout(self):
        """
        Открывает меню и нажимает на ссылку выхода.
        """
        log.info("Выход из системы.")
        self.menu_button.click()
        self.logout_link.click()
