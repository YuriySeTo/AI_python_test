#!/usr/bin/env python3
"""Предсказывает потенциальные баги в коде"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from google import genai
from gemini.config import GEMINI_API_KEY, MODEL_NAME, PAGES_DIR, TESTS_DIR

client = genai.Client(api_key=GEMINI_API_KEY)


def predict_bugs() -> str:
    all_code = ""

    for directory in [PAGES_DIR, TESTS_DIR]:
        for file in sorted(directory.glob("*.py")):
            if file.name != "__init__.py":
                with open(file, 'r', encoding='utf-8') as f:
                    content = f.read()[:1500]
                    all_code += f"\n# {file.name}\n{content}\n...\n"

    prompt = f"""
    Проанализируй этот код:

    {all_code}

    Предскажи ТОП-5 потенциальных багов.

    Для каждого бага укажи:
    - Где проблема
    - Как воспроизвести
    - Как исправить
    - Вероятность (High/Medium/Low)
    """

    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text


if __name__ == "__main__":
    print("=" * 60)
    print("🔮 АНАЛИЗ ПОТЕНЦИАЛЬНЫХ БАГОВ")
    print("=" * 60)
    print(predict_bugs())