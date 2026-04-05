#!/usr/bin/env python3
"""Gemini QA Assistant — главный помощник для твоего SauceDemo проекта"""

import sys
import os
from pathlib import Path  # 👈 ЭТО БЫЛО ПРОПУЩЕНО!

# Добавляем корень проекта в пути
sys.path.insert(0, str(Path(__file__).parent.parent))

from google import genai
from gemini.config import GEMINI_API_KEY, MODEL_NAME, PAGES_DIR, TESTS_DIR, UTILS_DIR, PROJECT_ROOT

# Настройка Gemini
client = genai.Client(api_key=GEMINI_API_KEY)
model = "gemini-2.0-flash"  # модель указывается при запросе


def ask_gemini(prompt: str) -> str:
    """Отправляет промпт в Gemini и возвращает ответ"""
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"❌ Ошибка Gemini: {e}"


def get_project_context(max_chars_per_file: int = 2000) -> str:
    """Собирает контекст проекта для анализа"""
    context = "=== СТРУКТУРА ПРОЕКТА ===\n"
    context += f"Корень проекта: {PROJECT_ROOT}\n\n"

    # Читаем Page Objects
    context += "=== PAGE OBJECTS ===\n"
    if PAGES_DIR.exists():
        for file in sorted(PAGES_DIR.glob("*.py")):
            if file.name != "__init__.py":
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()[:max_chars_per_file]
                    context += f"\n### {file.name}\n{content}\n...\n"
    else:
        context += "Папка pages не найдена\n"

    # Читаем тесты
    context += "\n=== TESTS ===\n"
    if TESTS_DIR.exists():
        for file in sorted(TESTS_DIR.glob("*.py")):
            if file.name != "__init__.py":
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()[:max_chars_per_file]
                    context += f"\n### {file.name}\n{content}\n...\n"
    else:
        context += "Папка tests не найдена\n"

    # Читаем utils (если есть)
    context += "\n=== UTILS ===\n"
    if UTILS_DIR.exists():
        for file in sorted(UTILS_DIR.glob("*.py")):
            if file.name != "__init__.py":
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()[:max_chars_per_file]
                    context += f"\n### {file.name}\n{content}\n...\n"
    else:
        context += "Папка utils не найдена (не критично)\n"

    return context


def review_all_page_objects() -> str:
    """Ревью всех Page Objects"""
    context = get_project_context()
    prompt = f"""
    Ты эксперт по Playwright + Python + Page Object Pattern.
    Проанализируй все Page Objects этого проекта:

    {context}

    Оцени:
    1. 🔴 Нарушения принципов POM (слишком много логики в page object)
    2. 🟡 Проблемные селекторы (нестабильные, слишком длинные)
    3. 🟢 Улучшения читаемости и переиспользования
    4. 📐 Лучшие практики для каждого файла

    Дай конкретные исправления с кодом.
    """
    return ask_gemini(prompt)


def review_tests() -> str:
    """Ревью тестов"""
    context = get_project_context()
    prompt = f"""
    Проанализируй тесты в папке tests:

    {context}

    Оцени:
    1. Покрытие позитивных/негативных сценариев
    2. Независимость тестов друг от друга
    3. Использование фикстур (conftest.py)
    4. Ассерты (достаточно ли их)
    5. Потенциальные флаки (нестабильные тесты)

    Предложи 3-5 новых тест-кейсов для SauceDemo.
    """
    return ask_gemini(prompt)


def suggest_new_tests(feature: str = "") -> str:
    """Генерирует новые тесты"""
    if not feature:
        feature = "корзина, оформление заказа, фильтрация товаров"

    # Пытаемся прочитать существующие Page Objects для контекста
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

    Существующие Page Objects (используй их):
    {page_objects_context}

    Требования:
    - Используй существующие Page Objects (login_page, inventory_page, cart_page, checkout_pages)
    - Добавь параметризацию где нужно
    - Покрой граничные и негативные сценарии
    - Добавь логирование

    Выдай ТОЛЬКО код тестов (каждый тест отдельной функцией с именем test_...).
    """
    return ask_gemini(prompt)


def diagnose_failed_test(error_output: str) -> str:
    """Диагностирует упавший тест"""
    context = get_project_context(max_chars_per_file=1500)
    prompt = f"""
    Тест упал с ошибкой:

    {error_output[:3000]}

    Контекст проекта:
    {context[:3000]}

    Диагностируй:
    1. Какая именно операция сломалась
    2. Какой Page Object или селектор вероятно виноват
    3. Предложи исправление (конкретный код)
    4. Напиши, как воспроизвести локально
    """
    return ask_gemini(prompt)


def optimize_selectors() -> str:
    """Находит и исправляет плохие селекторы"""
    context = get_project_context()
    prompt = f"""
    Найди в Page Objects плохие селекторы:

    {context}

    Плохие селекторы = которые содержат:
    - длинные CSS пути (.parent .child .grandchild .target)
    - позиционные индексы (nth-child)
    - динамические классы (css-классы с хешами)

    Для каждого предложи альтернативу с get_by_role, get_by_text, data-testid.

    Выдай таблицу: "Старый селектор → Новый селектор → Почему лучше"
    """
    return ask_gemini(prompt)


def generate_conftest_improvements() -> str:
    """Улучшает conftest.py"""
    conftest_path = TESTS_DIR / "conftest.py"
    if conftest_path.exists():
        with open(conftest_path, 'r', encoding='utf-8') as f:
            conftest_content = f.read()
    else:
        conftest_content = "# conftest.py не найден"

    prompt = f"""
    Улучши этот conftest.py для проекта SauceDemo:

    {conftest_content}

    Добавь:
    - Фикстуры для разных типов пользователей (standard_user, locked_out_user, problem_user)
    - Скриншоты при падении тестов
    - Видео запись тестов (playwright video)
    - Автоматический анализ ошибок через Gemini (опционально)

    Выдай улучшенный conftest.py целиком.
    """
    return ask_gemini(prompt)


# CLI интерфейс
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║   🤖 GEMINI QA ASSISTANT для SauceDemo проекта               ║
    ╚══════════════════════════════════════════════════════════════╝

    Доступные команды:

    1  → Ревью всех Page Objects
    2  → Ревью тестов
    3  → Сгенерировать новые тесты
    4  → Диагностика упавшего теста (вставь ошибку)
    5  → Оптимизация селекторов
    6  → Улучшить conftest.py
    """)

    choice = input("Выбери команду (1-6): ").strip()

    if choice == "1":
        print("\n" + "=" * 60)
        print("🤖 АНАЛИЗ PAGE OBJECTS...")
        print("=" * 60)
        print(review_all_page_objects())
    elif choice == "2":
        print("\n" + "=" * 60)
        print("🤖 АНАЛИЗ ТЕСТОВ...")
        print("=" * 60)
        print(review_tests())
    elif choice == "3":
        feature = input("Какие фичи покрыть? (Enter для стандартных): ").strip()
        print("\n" + "=" * 60)
        print("🤖 ГЕНЕРАЦИЯ ТЕСТОВ...")
        print("=" * 60)
        print(suggest_new_tests(feature))
    elif choice == "4":
        print("Вставь вывод ошибки (Enter, затем Ctrl+D для окончания):")
        error = sys.stdin.read()
        print("\n" + "=" * 60)
        print("🤖 ДИАГНОСТИКА...")
        print("=" * 60)
        print(diagnose_failed_test(error))
    elif choice == "5":
        print("\n" + "=" * 60)
        print("🤖 ОПТИМИЗАЦИЯ СЕЛЕКТОРОВ...")
        print("=" * 60)
        print(optimize_selectors())
    elif choice == "6":
        print("\n" + "=" * 60)
        print("🤖 УЛУЧШЕНИЕ CONFTEST...")
        print("=" * 60)
        print(generate_conftest_improvements())
    else:
        print("❌ Неверная команда")