from playwright.sync_api import Page
from utils.logger import get_logger

# Получаем логгер для текущего модуля
log = get_logger(__name__)


class BasePage:
    """
    Класс BasePage служит основой для всех Page Object.
    Он включает в себя базовые методы для взаимодействия с веб-страницей.
    """

    def __init__(self, page: Page):
        """
        Конструктор для BasePage.
        :param page: Экземпляр Playwright Page.
        """
        self.page = page
        self.base_url = "https://www.saucedemo.com"
        log.info(f"BasePage инициализирован для {self.__class__.__name__}")

    def navigate(self, path=""):
        """
        Переходит по указанному пути относительно базового URL.
        :param path: Путь для навигации. По умолчанию - базовый URL.
        """
        url = self.base_url + path
        log.info(f"Переход по URL: {url}")
        self.page.goto(url)

    def is_visible(self, selector: str) -> bool:
        """
        Проверяет, видим ли элемент, определенный селектором.
        :param selector: Селектор элемента.
        :return: True, если элемент видим, иначе False.
        """
        log.info(f"Проверка видимости элемента с селектором: {selector}")
        return self.page.is_visible(selector)
