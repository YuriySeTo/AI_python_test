#!/usr/bin/env python3
"""Проверяет корректность Page Objects"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from google import genai
from gemini.config import GEMINI_API_KEY, MODEL_NAME, PAGES_DIR

client = genai.Client(api_key=GEMINI_API_KEY)


def validate_page_objects() -> str:
    all_pages = ""
    for file in sorted(PAGES_DIR.glob("*.py")):
        if file.name != "__init__.py":
            with open(file, 'r', encoding='utf-8') as f:
                content = f.read()[:2000]
                all_pages += f"\n### {file.name}\n{content}\n"

    prompt = f"""
    Найди в этих Page Objects ошибки:

    {all_pages}

    Проверь:
    1. Все ли методы возвращают self?
    2. Есть ли дублирование кода?
    3. Правильно ли обрабатываются ожидания?
    4. Нет ли прямых обращений к page вне BasePage?

    Для каждой ошибки дай исправление.
    """

    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text


if __name__ == "__main__":
    print("=" * 60)
    print("🔍 ВАЛИДАЦИЯ PAGE OBJECTS")
    print("=" * 60)
    print(validate_page_objects())