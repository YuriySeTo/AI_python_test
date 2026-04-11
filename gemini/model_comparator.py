#!/usr/bin/env python3
"""Сравнение AI-моделей на одном промпте"""

import time
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


def _ask_gemini(prompt: str, model_name: str) -> str:
    """Запрос к Gemini API"""
    try:
        from google import genai
        from gemini.config import GEMINI_API_KEY

        client = genai.Client(api_key=GEMINI_API_KEY)
        response = client.models.generate_content(
            model=model_name,
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"❌ Ошибка Gemini: {e}"


def _ask_ollama(prompt: str, model_name: str) -> str:
    """Запрос к локальной Ollama"""
    import subprocess
    try:
        result = subprocess.run(
            ["ollama", "run", model_name],
            input=prompt,
            capture_output=True,
            text=True,
            encoding='utf-8'
        )
        return result.stdout.strip()
    except Exception as e:
        return f"❌ Ошибка Ollama: {e}"


def compare_models(prompt: str):
    """Сравнивает разные модели на одном промпте"""

    models = [
        {"name": "☁️ Gemini", "type": "gemini", "model": "gemini-2.0-flash"},
        {"name": "🖥️ Ollama/Mistral", "type": "ollama", "model": "mistral"},
        {"name": "⚡ Ollama/Phi3", "type": "ollama", "model": "phi3"},
    ]

    print("\n" + "═" * 70)
    print("🤖 СРАВНЕНИЕ AI-МОДЕЛЕЙ")
    print(f"📝 Промпт: {prompt[:80]}..." if len(prompt) > 80 else f"📝 Промпт: {prompt}")
    print("═" * 70)

    results = []

    for model_info in models:
        print(f"\n🔄 Тестируем {model_info['name']}...")
        start_time = time.time()

        if model_info["type"] == "gemini":
            response = _ask_gemini(prompt, model_info["model"])
        elif model_info["type"] == "ollama":
            response = _ask_ollama(prompt, model_info["model"])
        else:
            response = "❌ Неизвестный тип модели"

        duration = int((time.time() - start_time) * 1000)

        results.append({
            "name": model_info["name"],
            "duration_ms": duration,
            "response_length": len(response),
            "response_preview": response[:300] + "..." if len(response) > 300 else response,
        })

        print(f"   ⏱️  Время: {duration} мс")
        print(f"   📏 Длина ответа: {len(response)} символов")

    # Вывод сравнения
    print("\n" + "═" * 70)
    print("📊 РЕЗУЛЬТАТЫ СРАВНЕНИЯ")
    print("═" * 70)

    fastest = min(results, key=lambda x: x["duration_ms"])
    longest = max(results, key=lambda x: x["response_length"])

    for r in results:
        emoji = "🏆" if r == fastest else "📌"
        print(f"\n{emoji} {r['name']}:")
        print(f"   Время: {r['duration_ms']} мс")
        print(f"   Длина: {r['response_length']} символов")
        print(f"   Ответ: {r['response_preview'][:200]}")

    print("\n" + "═" * 70)
    print(f"🏆 Самая быстрая: {fastest['name']} ({fastest['duration_ms']} мс)")
    print(f"📝 Самый подробный: {longest['name']} ({longest['response_length']} символов)")
    print("═" * 70)


if __name__ == "__main__":
    test_prompt = "Напиши 3 коротких тест-кейса для проверки авторизации"
    compare_models(test_prompt)