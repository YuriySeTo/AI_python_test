from playwright.sync_api import Page
import allure
from pages.base_page import BasePage
from utils.logger import get_logger

# Получаем логгер для текущего модуля
log = get_logger(__name__)


class LoginPage(BasePage):
    """
    LoginPage инкапсулирует локаторы и действия для страницы входа Sauce Labs.
    """

    def __init__(self, page: Page):
        """
        Конструктор для LoginPage.
        :param page: Экземпляр Playwright Page.
        """
        super().__init__(page)
        # Локаторы для элементов страницы входа
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("[data-test='error']")

    @allure.step("Открыть страницу входа")
    def open(self):
        """
        Переходит на страницу входа.
        """
        log.info("Переход на страницу входа.")
        self.navigate("/")

    @allure.step("Выполнить вход с именем пользователя: '{username}' и паролем: '{password}'")
    def login(self, username, password):
        """
        Заполняет форму входа и отправляет ее.
        :param username: Имя пользователя для ввода.
        :param password: Пароль для ввода.
        """
        log.info(f"Попытка входа с именем пользователя: {username}")

        log.info("Ввод имени пользователя.")
        self.username_input.fill(username)

        log.info("Ввод пароля.")
        self.password_input.fill(password)

        log.info("Нажатие кнопки 'Войти'.")
        self.login_button.click()

    @allure.step("Получить текст сообщения об ошибке")
    def get_error_message(self) -> str:
        """
        Получает текст из элемента сообщения об ошибке.
        :return: Текст сообщения об ошибке.
        """
        log.info("Получение текста сообщения об ошибке.")
        return self.error_message.text_content()
