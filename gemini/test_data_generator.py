#!/usr/bin/env python3
"""Генерирует тестовые данные для SauceDemo"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from google import genai
from gemini.config import GEMINI_API_KEY, MODEL_NAME

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_test_data() -> str:
    prompt = """
    Сгенерируй тестовые данные для SauceDemo в формате Python словаря:

    1. 5 разных пользователей
    2. Разные типы товаров
    3. Негативные сценарии
    4. Граничные значения

    Формат:
    test_data = {
        "users": [...],
        "products": [...],
        "negative_scenarios": [...]
    }
    """

    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text


if __name__ == "__main__":
    print("=" * 60)
    print("📊 ГЕНЕРАЦИЯ ТЕСТОВЫХ ДАННЫХ")
    print("=" * 60)
    print(generate_test_data())