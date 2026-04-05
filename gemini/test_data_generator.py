#!/usr/bin/env python3
"""Генерирует тестовые данные для SauceDemo"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from gemini.qa_assistant import ask_gemini

def generate_test_data() -> str:
    prompt = """
    Сгенерируй тестовые данные для SauceDemo в формате Python словаря:

    Требования:
    1. 5 разных пользователей (standard_user, problem_user, performance_glitch_user, error_user, visual_user)
    2. Разные типы товаров (по одному, несколько, все)
    3. Негативные сценарии (пустая корзина, неверный адрес)
    4. Граничные значения (максимальное количество товаров)
    5. Инъекционные данные для полей ввода

    Формат вывода:
    ```python
    test_data = {
        "users": [
            {"username": "standard_user", "password": "secret_sauce", "expected": "success"},
            ...
        ],
        "products": [...],
        "negative_scenarios": [...],
        "edge_cases": [...]
    }