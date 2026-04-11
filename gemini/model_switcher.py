#!/usr/bin/env python3
"""Переключатель AI-моделей с подсчётом токенов"""

import subprocess
import json
import time
from pathlib import Path
from datetime import datetime

# Доступные модели
MODELS = {
    "1": {
        "name": "Gemini (облачная)",
        "type": "gemini",
        "model_name": "gemini-2.0-flash",
        "requires_api_key": True
    },
    "2": {
        "name": "Mistral API (облачная)",
        "type": "mistral_api",
        "model_name": "mistral-small-latest",
        "requires_api_key": True
    },
    "3": {
        "name": "Ollama (локальная / Qwen2.5:7b)",
        "type": "ollama",
        "model_name": "qwen2.5:7b",
        "requires_api_key": False
    }
}

# ПО УМОЛЧАНИЮ ИСПОЛЬЗУЕМ OLLAMA (локальную)
CURRENT_MODEL = MODELS["3"]

# Файл для статистики токенов
PROJECT_ROOT = Path(__file__).parent.parent
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
TOKEN_STATS_FILE = ARTIFACTS_DIR / "token_stats.json"


def init_token_stats():
    """Инициализирует файл статистики"""
    ARTIFACTS_DIR.mkdir(exist_ok=True)
    if not TOKEN_STATS_FILE.exists():
        with open(TOKEN_STATS_FILE, 'w', encoding='utf-8') as f:
            json.dump({"total_tokens": 0, "total_input": 0, "total_output": 0, "requests": []}, f)


def save_token_usage(model: str, input_tokens: int, output_tokens: int, duration_ms: int, prompt_preview: str = ""):
    """Сохраняет статистику использования токенов"""
    init_token_stats()

    with open(TOKEN_STATS_FILE, 'r', encoding='utf-8') as f:
        stats = json.load(f)

    total_tokens = input_tokens + output_tokens

    request_record = {
        "timestamp": datetime.now().isoformat(),
        "model": model,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
        "duration_ms": duration_ms,
        "prompt_preview": prompt_preview[:100] + "..." if len(prompt_preview) > 100 else prompt_preview
    }

    stats["requests"].append(request_record)
    stats["total_tokens"] += total_tokens
    stats["total_input"] += input_tokens
    stats["total_output"] += output_tokens

    with open(TOKEN_STATS_FILE, 'w', encoding='utf-8') as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)

    return total_tokens


def get_token_stats() -> dict:
    """Возвращает текущую статистику токенов"""
    init_token_stats()
    with open(TOKEN_STATS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def print_token_stats():
    """Красиво выводит статистику токенов"""
    stats = get_token_stats()

    print("\n" + "═" * 50)
    print("📊 AI ТОКЕН-СТАТИСТИКА")
    print("═" * 50)
    print(f"  📥 Всего input токенов:  {stats['total_input']:,}")
    print(f"  📤 Всего output токенов: {stats['total_output']:,}")
    print(f"  🔄 Всего токенов:       {stats['total_tokens']:,}")
    print(f"  📨 Всего запросов:      {len(stats['requests'])}")

    if stats['total_tokens'] > 0:
        print(f"\n  💰 Примерная стоимость (по тарифам OpenAI):")
        print(f"     ~${stats['total_input'] * 0.000001:.6f} (input)")
        print(f"     ~${stats['total_output'] * 0.000002:.6f} (output)")

    print("═" * 50)


def set_model(choice: str):
    """Устанавливает текущую модель"""
    global CURRENT_MODEL
    if choice in MODELS:
        CURRENT_MODEL = MODELS[choice]
        return True
    return False


def get_current_model():
    """Возвращает текущую модель"""
    return CURRENT_MODEL


def get_current_model_name() -> str:
    """Возвращает имя текущей модели"""
    return CURRENT_MODEL["name"]


def get_models_menu() -> str:
    """Возвращает строку меню для выбора модели"""
    menu = "\n📡 Доступные AI-модели:\n"
    menu += "  1. ☁️  Gemini (облачная) — мощная, нужен API ключ\n"
    menu += "  2. ☁️  Mistral API (облачная) — через API mistral.ai, нужен ключ\n"
    menu += "  3. 🖥️  Ollama (локальная) — Qwen2.5:7b, без интернета, без ключей\n"
    return menu


def _ask_gemini(prompt: str, model_name: str) -> str:
    """Запрос к Gemini API"""
    try:
        from google import genai
        from gemini.config import GEMINI_API_KEY

        start_time = time.time()
        client = genai.Client(api_key=GEMINI_API_KEY)

        response = client.models.generate_content(
            model=model_name,
            contents=prompt
        )

        duration_ms = int((time.time() - start_time) * 1000)

        input_tokens = len(prompt) // 4
        output_tokens = len(response.text) // 4

        save_token_usage(f"gemini/{model_name}", input_tokens, output_tokens, duration_ms, prompt[:200])

        print(f"\n⚡ Запрос к {model_name}: {input_tokens} → {output_tokens} токенов ({duration_ms} мс)")

        return response.text
    except Exception as e:
        return f"❌ Ошибка Gemini: {e}"


def _ask_mistral_api(prompt: str, model_name: str) -> str:
    """Запрос к Mistral API (облачная)"""
    try:
        from gemini.config import MISTRAL_API_KEY
        import urllib.request
        import json

        api_key = MISTRAL_API_KEY
        if not api_key or api_key == "твой_mistral_api_ключ":
            return "❌ Mistral API ключ не настроен!"

        start_time = time.time()

        url = "https://api.mistral.ai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": model_name,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }

        req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode())
            response_text = result["choices"][0]["message"]["content"]

        duration_ms = int((time.time() - start_time) * 1000)

        input_tokens = len(prompt) // 4
        output_tokens = len(response_text) // 4

        save_token_usage(f"mistral/{model_name}", input_tokens, output_tokens, duration_ms, prompt[:200])

        print(f"\n⚡ Запрос к {model_name}: {input_tokens} → {output_tokens} токенов ({duration_ms} мс)")

        return response_text
    except Exception as e:
        return f"❌ Ошибка Mistral API: {e}"


def _ask_ollama(prompt: str, model_name: str) -> str:
    """Запрос к локальной Ollama"""
    try:
        start_time = time.time()

        result = subprocess.run(
            ["ollama", "run", model_name],
            input=prompt,
            capture_output=True,
            text=True,
            encoding='utf-8',
            timeout=180
        )

        duration_ms = int((time.time() - start_time) * 1000)

        input_tokens = len(prompt) // 4
        output_tokens = len(result.stdout) // 4

        save_token_usage(f"ollama/{model_name}", input_tokens, output_tokens, duration_ms, prompt[:200])

        print(f"\n⚡ Запрос к {model_name}: {input_tokens} → {output_tokens} токенов ({duration_ms} мс)")

        return result.stdout.strip()
    except subprocess.TimeoutExpired:
        return f"❌ Ollama: запрос слишком долгий (таймаут 180 сек)"
    except Exception as e:
        return f"❌ Ошибка Ollama: {e}"


def ask(prompt: str) -> str:
    """Отправляет запрос к выбранной модели"""
    if CURRENT_MODEL is None:
        return "❌ Модель не выбрана! Сначала выбери модель в меню."

    if CURRENT_MODEL["type"] == "gemini":
        return _ask_gemini(prompt, CURRENT_MODEL["model_name"])
    elif CURRENT_MODEL["type"] == "mistral_api":
        return _ask_mistral_api(prompt, CURRENT_MODEL["model_name"])
    elif CURRENT_MODEL["type"] == "ollama":
        return _ask_ollama(prompt, CURRENT_MODEL["model_name"])
    else:
        return f"❌ Неизвестный тип модели: {CURRENT_MODEL['type']}"


def check_model_available(model_choice: str) -> bool:
    """Проверяет, доступна ли выбранная модель"""
    model = MODELS.get(model_choice)
    if not model:
        return False

    if model["type"] == "ollama":
        result = subprocess.run(["ollama", "list"], capture_output=True, text=True)
        if model["model_name"] not in result.stdout:
            print(f"⚠️ Модель {model['model_name']} не установлена. Установи: ollama pull {model['model_name']}")
            return False
    elif model["type"] == "gemini":
        try:
            from gemini.config import GEMINI_API_KEY
            if not GEMINI_API_KEY or GEMINI_API_KEY == "AIzaSy...":
                print("⚠️ API ключ Gemini не настроен. Проверь config.py")
                return False
        except:
            print("⚠️ Ошибка импорта config.py")
            return False
    elif model["type"] == "mistral_api":
        try:
            from gemini.config import MISTRAL_API_KEY
            if not MISTRAL_API_KEY or MISTRAL_API_KEY == "твой_mistral_api_ключ":
                print("⚠️ API ключ Mistral не настроен. Проверь config.py")
                return False
        except:
            print("⚠️ Ошибка импорта config.py")
            return False

    return True


if __name__ == "__main__":
    print("Тестирование model_switcher...")
    test_prompt = "Привет! Напиши 'OK'"
    print(f"Текущая модель: {get_current_model_name()}")
    print(f"Ответ: {ask(test_prompt)}")
    print_token_stats()