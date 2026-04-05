#!/usr/bin/env python3
"""Универсальное меню для запуска всех инструментов Gemini"""

import subprocess
import sys
from pathlib import Path


def clear_screen():
    """Очищает экран"""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def show_menu():
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    🤖 GEMINI QA TOOLKIT — SauceDemo                          ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  📋 ОСНОВНЫЕ ИНСТРУМЕНТЫ (для твоего проекта):                              ║
║                                                                              ║
║    1. 🧐 Ревью всех Page Objects                                            ║
║    2. 🧪 Ревью тестов                                                        ║
║    3. ✨ Генерация новых тестов                                              ║
║    4. 🔧 Диагностика упавшего теста                                          ║
║    5. 🎯 Оптимизация селекторов                                              ║
║    6. 📝 Улучшить conftest.py                                                ║
║                                                                              ║
║  🔬 НОУ-ХАУ (не привязаны к проекту, просто для впечатления):              ║
║                                                                              ║
║    7. 😊 Эмоциональный анализ кода                                           ║
║    8. ⏰ Детектор опасных time.sleep()                                       ║
║    9. 💥 Генератор тестовых катастроф                                        ║
║    10. 👃 Анализатор "запахов кода"                                          ║
║                                                                              ║
║    0. 🚪 Выход                                                               ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
""")


def run_module(module_name: str):
    """Запускает указанный модуль"""
    subprocess.run(
        [sys.executable, "-m", f"gemini.{module_name}"],
        capture_output=False,
        text=True
    )


def emotional_analysis():
    """Эмоциональный анализ тестов (ноу-хау)"""
    from google import genai
    from gemini.config import GEMINI_API_KEY, MODEL_NAME

    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel(MODEL_NAME)

    test_file = input("📁 Введи путь к тесту (например: tests/test_saucedemo.py): ")
    test_path = Path(test_file)

    if not test_path.exists():
        print(f"❌ Файл {test_file} не найден")
        return

    with open(test_path, 'r', encoding='utf-8') as f:
        code = f.read()

    prompt = f"""
    Проанализируй эмоциональную окраску этого теста:

    {code[:2000]}

    Оцени по шкале:
    - 😊 Оптимистичный (тест предполагает, что всё работает)
    - 😰 Пессимистичный (тест ожидает ошибок)
    - 🤬 Агрессивный (много негативных проверок)
    - 🧘 Дзен-стиль (сбалансированный)

    Почему тест написан в таком стиле? Что это говорит о разработчике?
    Дай ответ в дружеском, немного юмористическом тоне.
    """

    print("\n" + "=" * 60)
    print("😊 ЭМОЦИОНАЛЬНЫЙ АНАЛИЗ")
    print("=" * 60)
    print(model.generate_content(prompt).text)


def sleep_detector():
    """Детектор time.sleep()"""
    import google.generativeai as genai
    from gemini.config import GEMINI_API_KEY, MODEL_NAME

    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel(MODEL_NAME)

    test_file = input("📁 Введи путь к тесту: ")
    test_path = Path(test_file)

    if not test_path.exists():
        print(f"❌ Файл {test_file} не найден")
        return

    with open(test_path, 'r', encoding='utf-8') as f:
        code = f.read()

    prompt = f"""
    Найди все time.sleep() в этом коде:

    {code}

    Для каждого укажи:
    1. Почему это плохо (нестабильность, замедление)
    2. На что заменить (wait_for_selector, wait_for_load_state, expect)
    3. Пример исправления

    Если sleep'ов нет — похвали разработчика и дай совет, как не начать их использовать.
    """

    print("\n" + "=" * 60)
    print("⏰ ДЕТЕКТОР TIME.SLEEP()")
    print("=" * 60)
    print(model.generate_content(prompt).text)


def chaos_generator():
    """Генератор катастроф"""
    import google.generativeai as genai
    from gemini.config import GEMINI_API_KEY, MODEL_NAME

    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel(MODEL_NAME)

    feature = input("💡 Опиши фичу для тестирования (например: 'форма логина'): ")

    prompt = f"""
    Ты злобный QA-инженер с чёрным юмором. Придумай 5 способов сломать тест для фичи: "{feature}"

    Способы должны быть:
    - Реалистичными (не выдуманными)
    - Неочевидными (не первый пришедший в голову)
    - Смешными (добавь юмор)

    Например: "Эмулятор дёргает мышкой в момент клика" или "Сеть отваливается на 0.5 секунды"

    Для каждого способа опиши:
    - Что произойдёт
    - Как тест отреагирует
    - Как защититься от такого сценария
    """

    print("\n" + "=" * 60)
    print("💥 ГЕНЕРАТОР ТЕСТОВЫХ КАТАСТРОФ")
    print("=" * 60)
    print(model.generate_content(prompt).text)


def smell_detector():
    """Анализатор запахов кода"""
    import google.generativeai as genai
    from gemini.config import GEMINI_API_KEY, MODEL_NAME

    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel(MODEL_NAME)

    test_file = input("📁 Введи путь к тесту: ")
    test_path = Path(test_file)

    if not test_path.exists():
        print(f"❌ Файл {test_file} не найден")
        return

    with open(test_path, 'r', encoding='utf-8') as f:
        code = f.read()

    prompt = f"""
    Найди "запахи кода" в этих тестах:

    {code[:3000]}

    Запахи для поиска:
    - 🦨 Дублирование (один и тот же код в 3+ местах)
    - 🐍 Длинные тесты (>30 строк кода)
    - 🐌 Медленные тесты (подозрительные ожидания)
    - 🔗 Зацепленные тесты (зависят от порядка выполнения)
    - 📦 Перегруженный Page Object (слишком много методов)

    Для каждого запаха дай рефакторинг (конкретный код).
    Используй эмодзи и будь чуть-чуть саркастичным.
    """

    print("\n" + "=" * 60)
    print("👃 АНАЛИЗАТОР ЗАПАХОВ КОДА")
    print("=" * 60)
    print(model.generate_content(prompt).text)


if __name__ == "__main__":
    while True:
        clear_screen()
        show_menu()

        choice = input("👉 Выбери опцию (0-10): ").strip()

        if choice == "1":
            run_module("qa_assistant")
        elif choice == "2":
            run_module("qa_assistant")
        elif choice == "3":
            run_module("qa_assistant")
        elif choice == "4":
            run_module("qa_assistant")
        elif choice == "5":
            run_module("qa_assistant")
        elif choice == "6":
            run_module("qa_assistant")
        elif choice == "7":
            emotional_analysis()
        elif choice == "8":
            sleep_detector()
        elif choice == "9":
            chaos_generator()
        elif choice == "10":
            smell_detector()
        elif choice == "0":
            print("👋 До свидания, Юрий! Хорошего кодинга!")
            break
        else:
            print("❌ Неверный выбор. Нажми Enter...")

        input("\n📌 Нажми Enter для возврата в меню...")