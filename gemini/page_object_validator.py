#!/usr/bin/env python3
"""Проверяет корректность Page Objects"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from gemini.qa_assistant import ask_gemini, get_project_context


def validate_page_objects() -> str:
    """Находит ошибки в Page Objects"""
    context = get_project_context()

    prompt = f"""
    Найди в этих Page Objects ошибки и нарушения лучших практик:

    {context}

    Проверь:
    1. Все ли методы возвращают self для chaining?
    2. Есть ли дублирование кода между страницами?
    3. Правильно ли обрабатываются ожидания (wait_for_selector)?
    4. Нет ли прямых обращений к page вне BasePage?
    5. Корректно ли работают переходы между страницами?

    Для каждой ошибки дай исправление.
    """
    return ask_gemini(prompt)


if __name__ == "__main__":
    print("=" * 60)
    print("🔍 ВАЛИДАЦИЯ PAGE OBJECTS")
    print("=" * 60)
    print(validate_page_objects())