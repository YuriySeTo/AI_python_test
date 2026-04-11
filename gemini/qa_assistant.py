#!/usr/bin/env python3
"""Gemini QA Assistant для SauceDemo проекта (с поддержкой переключения моделей)"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from gemini.model_switcher import ask
from gemini.config import PAGES_DIR, TESTS_DIR, PROJECT_ROOT


def get_project_context(max_chars_per_file: int = 2000) -> str:
    """Собирает контекст проекта для анализа"""
    context = "=== СТРУКТУРА ПРОЕКТА ===\n"
    context += f"Корень проекта: {PROJECT_ROOT}\n\n"

    context += "=== PAGE OBJECTS ===\n"
    if PAGES_DIR.exists():
        for file in sorted(PAGES_DIR.glob("*.py")):
            if file.name != "__init__.py":
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()[:2000]
                    context += f"\n### {file.name}\n{content}\n...\n"
    else:
        context += "Папка pages не найдена\n"

    context += "\n=== TESTS ===\n"
    if TESTS_DIR.exists():
        for file in sorted(TESTS_DIR.glob("*.py")):
            if file.name != "__init__.py":
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()[:2000]
                    context += f"\n### {file.name}\n{content}\n...\n"
    else:
        context += "Папка tests не найдена\n"

    return context


def review_all_page_objects() -> str:
    context = get_project_context()
    prompt = f"""
    Ты эксперт по Playwright + Python + Page Object Pattern.
    Проанализируй все Page Objects этого проекта:

    {context}

    Оцени:
    1. 🔴 Нарушения принципов POM
    2. 🟡 Проблемные селекторы
    3. 🟢 Улучшения читаемости

    Дай конкретные исправления с кодом.
    """
    return ask(prompt)


def review_tests() -> str:
    context = get_project_context()
    prompt = f"""
    Проанализируй тесты в папке tests:

    {context}

    Оцени:
    1. Покрытие позитивных/негативных сценариев
    2. Независимость тестов друг от друга
    3. Использование фикстур

    Предложи 3-5 новых тест-кейсов.
    """
    return ask(prompt)


def suggest_new_tests(feature: str = "") -> str:
    if not feature:
        feature = "корзина, оформление заказа, фильтрация товаров"

    page_objects_context = ""
    if PAGES_DIR.exists():
        for file in sorted(PAGES_DIR.glob("*.py")):
            if file.name != "__init__.py":
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()[:1000]
                    page_objects_context += f"\n### {file.name}\n{content}\n"

    prompt = f"""
    Сгенерируй 5 новых тестов для SauceDemo на Python + Playwright + Pytest.

    Фичи для покрытия: {feature}

    Существующие Page Objects:
    {page_objects_context}

    Выдай ТОЛЬКО код тестов.
    """
    return ask(prompt)


def diagnose_failed_test(error_output: str) -> str:
    context = get_project_context(max_chars_per_file=1500)
    prompt = f"""
    Тест упал с ошибкой:

    {error_output[:3000]}

    Контекст проекта:
    {context[:3000]}

    Диагностируй и предложи исправление.
    """
    return ask(prompt)


def optimize_selectors() -> str:
    context = get_project_context()
    prompt = f"""
    Найди в Page Objects плохие селекторы:

    {context}

    Для каждого предложи альтернативу.
    """
    return ask(prompt)


def generate_conftest_improvements() -> str:
    conftest_path = TESTS_DIR / "conftest.py"
    if conftest_path.exists():
        with open(conftest_path, 'r', encoding='utf-8') as f:
            conftest_content = f.read()
    else:
        conftest_content = "# conftest.py не найден"

    prompt = f"""
    Улучши этот conftest.py:

    {conftest_content}

    Добавь фикстуры, скриншоты при падении.
    """
    return ask(prompt)


if __name__ == "__main__":
    print("""
    🤖 QA ASSISTANT

    1 → Ревью Page Objects
    2 → Ревью тестов
    3 → Генерация тестов
    4 → Диагностика ошибки
    5 → Оптимизация селекторов
    6 → Улучшить conftest
    """)

    choice = input("Выбери (1-6): ")

    if choice == "1":
        print(review_all_page_objects())
    elif choice == "2":
        print(review_tests())
    elif choice == "3":
        feature = input("Фичи: ")
        print(suggest_new_tests(feature))
    elif choice == "4":
        print("Вставь ошибку (Ctrl+D):")
        error = sys.stdin.read()
        print(diagnose_failed_test(error))
    elif choice == "5":
        print(optimize_selectors())
    elif choice == "6":
        print(generate_conftest_improvements())