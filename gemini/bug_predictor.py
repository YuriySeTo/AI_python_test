#!/usr/bin/env python3
"""Предсказывает потенциальные баги в коде"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from gemini.qa_assistant import ask_gemini, get_project_context


def predict_bugs() -> str:
    """Анализирует код на потенциальные баги"""
    context = get_project_context(max_chars_per_file=1500)

    prompt = f"""
    Проанализируй этот код SauceDemo проекта:

    {context}

    Предскажи ТОП-5 потенциальных багов, которые могут возникнуть:
    1. При изменении DOM
    2. При сетевых проблемах
    3. При race conditions
    4. При неправильных данных от пользователя

    Для каждого бага укажи:
    - Где в коде проблема (конкретный файл и строка/метод)
    - Как воспроизвести
    - Как исправить (с кодом)
    - Вероятность (High/Medium/Low)

    Используй эмодзи и форматирование для читаемости.
    """
    return ask_gemini(prompt)


if __name__ == "__main__":
    print("=" * 60)
    print("🔮 АНАЛИЗ ПОТЕНЦИАЛЬНЫХ БАГОВ")
    print("=" * 60)
    print(predict_bugs())