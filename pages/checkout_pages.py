from playwright.sync_api import Page
import allure
from pages.base_page import BasePage
from utils.logger import get_logger

# Получаем логгер для текущего модуля
log = get_logger(__name__)


class CheckoutStepOnePage(BasePage):
    """
    Page Object для первого шага оформления заказа (информация о пользователе).
    """

    def __init__(self, page: Page):
        super().__init__(page)
        self.first_name_input = page.locator("#first-name")
        self.last_name_input = page.locator("#last-name")
        self.postal_code_input = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")

    @allure.step("Заполнить информацию о пользователе: {first_name}, {last_name}, {postal_code}")
    def fill_user_info(self, first_name: str, last_name: str, postal_code: str):
        """
        Заполняет форму с информацией о пользователе и переходит к следующему шагу.
        """
        log.info(f"Заполнение информации о пользователе: {first_name} {last_name}, {postal_code}")
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()


class CheckoutStepTwoPage(BasePage):
    """
    Page Object для второго шага оформления заказа (обзор).
    """

    def __init__(self, page: Page):
        super().__init__(page)
        self.finish_button = page.locator("#finish")

    @allure.step("Завершить оформление заказа")
    def finish_checkout(self):
        """
        Нажимает кнопку 'Finish' для завершения покупки.
        """
        log.info("Завершение процесса оформления заказа.")
        self.finish_button.click()


class CheckoutCompletePage(BasePage):
    """
    Page Object для страницы подтверждения заказа.
    """

    def __init__(self, page: Page):
        super().__init__(page)
        self.complete_header = page.locator(".complete-header")

    @allure.step("Получить сообщение о завершении")
    def get_complete_message(self) -> str:
        """
        Получает текст сообщения 'Thank you' после завершения заказа.
        :return: Текст сообщения о завершении.
        """
        log.info("Получение сообщения о завершении заказа.")
        return self.complete_header.text_content()
