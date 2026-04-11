import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://dzen.ru/?yredirect=true")
    page.locator(".haff12c5c > svg").click()
    page.locator("iframe[name=\"search_0.07119647511236749\"]").content_frame.get_by_role("combobox", name="Запрос").click()
    page.locator("iframe[name=\"search_0.07119647511236749\"]").content_frame.get_by_role("combobox", name="Запрос").fill("Аи захвати")
    page.locator("iframe[name=\"search_0.07119647511236749\"]").content_frame.get_by_role("combobox", name="Запрос").press("ControlOrMeta+ф")
    page.locator("iframe[name=\"search_0.07119647511236749\"]").content_frame.get_by_role("combobox", name="Запрос").fill("Аи захватиИИ")
    page.locator("iframe[name=\"search_0.07119647511236749\"]").content_frame.get_by_role("combobox", name="Запрос").press("ControlOrMeta+ф")
    page.locator("iframe[name=\"search_0.07119647511236749\"]").content_frame.get_by_role("combobox", name="Запрос").press("ControlOrMeta+ф")
    page.locator("iframe[name=\"search_0.07119647511236749\"]").content_frame.get_by_role("combobox", name="Запрос").fill("ИИ захватит мир?")
    page.locator("iframe[name=\"search_0.07119647511236749\"]").content_frame.get_by_role("combobox", name="Запрос").press("Enter")
    page.locator("iframe[name=\"search_0.07119647511236749\"]").content_frame.get_by_role("button", name="Найти").click()
    page1 = context.new_page()
    page1.goto("https://yandex.ru/search/?text=%D0%98%D0%98+%D0%B7%D0%B0%D1%85%D0%B2%D0%B0%D1%82%D0%B8%D1%82+%D0%BC%D0%B8%D1%80%3F&search_source=dzen_desktop_safe&msid=1775922430245376-15272380254798863338-dalc4lnwoy47t5vx-BAL&suggest_reqid=494858964177592242824304129608406")
    page1.goto("https://yandex.ru/search/?text=%D0%98%D0%98+%D0%B7%D0%B0%D1%85%D0%B2%D0%B0%D1%82%D0%B8%D1%82+%D0%BC%D0%B8%D1%80%3F&search_source=dzen_desktop_safe&lr=65")
    page1.close()
    page.close()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
