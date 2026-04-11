import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://dzen.ru/?yredirect=true")
    page.locator(".haff12c5c > svg").click()
    page.locator("iframe[name=\"search_0.1571639891576031\"]").content_frame.get_by_role("combobox", name="Запрос").click()
    page.locator("iframe[name=\"search_0.1571639891576031\"]").content_frame.get_by_role("combobox", name="Запрос").fill("ИИ сможет захватить мир?")
    with page.expect_popup() as page1_info:
        page.locator("iframe[name=\"search_0.1571639891576031\"]").content_frame.get_by_role("combobox", name="Запрос").press("Enter")
    page1 = page1_info.value
    page1.locator(".DistributionSplashScreenModalScene").click()
    page1.close()
    page.close()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
