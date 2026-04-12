#!/usr/bin/env python3
"""Универсальное меню для запуска всех инструментов Gemini"""

import subprocess
import sys
import json
import urllib.request
import time
from pathlib import Path
from datetime import datetime

# Глобальная переменная для хранения последних сгенерированных тестов
last_generated_tests = ""

# Текущая модель (по умолчанию Gemini)
current_model = "gemini"
current_model_name = "☁️ Gemini (облачная)"


def clear_screen():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def switch_model():
    """19. Переключение AI-модели"""
    global current_model, current_model_name

    print("\n" + "=" * 60)
    print("📡 19. ПЕРЕКЛЮЧЕНИЕ AI-МОДЕЛИ")
    print("=" * 60)
    print("""
    1. ☁️  Gemini (облачная) — мощная, нужен API ключ
    2. ☁️  Mistral API (облачная) — через API mistral.ai, нужен ключ
    3. 🖥️  Ollama (локальная) — без интернета, без ключей

    0. Назад
    """)

    choice = input("👉 Выбери модель (1-3, 0): ")

    if choice == "1":
        current_model = "gemini"
        current_model_name = "☁️ Gemini (облачная)"
        print("\n✅ Переключено на ☁️ Gemini")
    elif choice == "2":
        current_model = "mistral_api"
        current_model_name = "☁️ Mistral API (облачная)"
        print("\n✅ Переключено на ☁️ Mistral API")
    elif choice == "3":
        current_model = "ollama"
        current_model_name = "🖥️ Ollama (локальная)"
        print("\n✅ Переключено на 🖥️ Ollama")
    else:
        print("\n❌ Отмена")

    input("\n📌 Нажми Enter для продолжения...")


def ask_ai(prompt: str) -> str:
    """Отправляет запрос к выбранной модели"""
    global current_model

    if current_model == "gemini":
        return _ask_gemini(prompt)
    elif current_model == "mistral_api":
        return _ask_mistral_api(prompt)
    else:
        return _ask_ollama(prompt)


def _ask_gemini(prompt: str) -> str:
    """Запрос к Gemini API"""
    try:
        from google import genai
        from gemini.config import GEMINI_API_KEY

        client = genai.Client(api_key=GEMINI_API_KEY)
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"❌ Ошибка Gemini: {e}"


def _ask_mistral_api(prompt: str) -> str:
    """Запрос к Mistral API (облачная) с таймаутом 300 сек"""
    try:
        from gemini.config import MISTRAL_API_KEY

        api_key = MISTRAL_API_KEY
        if not api_key or api_key == "твой_mistral_api_ключ":
            return "❌ Mistral API ключ не настроен!"

        url = "https://api.mistral.ai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "mistral-small-latest",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }

        req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers)
        with urllib.request.urlopen(req, timeout=300) as response:
            result = json.loads(response.read().decode())
            return result["choices"][0]["message"]["content"]
    except Exception as e:
        return f"❌ Ошибка Mistral API: {e}"


def _ask_ollama(prompt: str) -> str:
    """Запрос к локальной Ollama с таймаутом 300 сек"""
    try:
        result = subprocess.run(
            ["ollama", "run", "mistral"],
            input=prompt,
            capture_output=True,
            text=True,
            encoding='utf-8',
            timeout=300
        )
        return result.stdout.strip()
    except subprocess.TimeoutExpired:
        return "❌ Ollama: запрос слишком долгий (таймаут 300 сек)"
    except Exception as e:
        return f"❌ Ошибка Ollama: {e}"


def show_menu():
    global last_generated_tests, current_model_name
    status = "✅ Есть" if last_generated_tests else "❌ Нет"

    print(f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║              🤖 AI-DRIVEN QA PIPELINE — SauceDemo                            ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  🧠 Текущая AI-модель: {current_model_name}                                    ║
║  📊 Статус тестов: {status}                                                   ║
║                                                                              ║
║  ┌─────────────────────────────────────────────────────────────────────────┐ ║
║  │ 1. ПОДГОТОВКА ТЕСТОВ                                                    │ ║
║  └─────────────────────────────────────────────────────────────────────────┘ ║
║    1. ✨ Сгенерировать тесты (через AI)                                      ║
║    2. 📂 Загрузить тесты из файла                                            ║
║    3. 🔍 Найти тесты в проекте (авто-поиск)                                  ║
║    4. 🎬 ЗАПИСАТЬ ТЕСТ ЧЕРЕЗ PLAYWRIGHT CODGEN                              ║
║    5. 🔄 Сбросить тесты                                                      ║
║                                                                              ║
║  ┌─────────────────────────────────────────────────────────────────────────┐ ║
║  │ 2. БЫСТРЫЕ ДЕЙСТВИЯ                                                     │ ║
║  └─────────────────────────────────────────────────────────────────────────┘ ║
║    6. 🚀 ЗАПУСТИТЬ ВСЁ (эмоции + sleep + анализ)                            ║
║                                                                              ║
║  ┌─────────────────────────────────────────────────────────────────────────┐ ║
║  │ 3. АНАЛИЗ (работает с загруженными тестами и вашим кодом)               │ ║
║  └─────────────────────────────────────────────────────────────────────────┘ ║
║    7. 🧐 Ревью Page Objects                                                 ║
║    8. 🧪 Ревью тестов                                                       ║
║    9. 🎯 Оптимизация селекторов                                             ║
║    10. 📝 Улучшить conftest.py                                              ║
║    11. 😊 Эмоциональный анализ                                              ║
║    12. ⏰ Детектор time.sleep()                                             ║
║    13. 🔍 Анализ качества кода                                              ║
║    14. 🔧 Диагностика упавшего теста                                        ║
║                                                                              ║
║  ┌─────────────────────────────────────────────────────────────────────────┐ ║
║  │ 4. ДОПОЛНИТЕЛЬНЫЕ ФИШКИ                                                 │ ║
║  └─────────────────────────────────────────────────────────────────────────┘ ║
║    15. 🤖 Сравнить модели                                                   ║
║    16. 🎭 Мем-генератор                                                     ║
║    17. 📊 Статистика токенов                                                ║
║    18. 💥 Генератор тестовых катастроф                                      ║
║    19. 🔄 Сменить AI-модель                                                 ║
║    20. 📊 Анализ логов Elasticsearch + Kibana + AI                          ║
║                                                                              ║
║    0. 🚪 Выход                                                              ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
""")


def find_tests_in_project():
    """3. Автоматический поиск тестов в проекте"""
    global last_generated_tests

    print("\n" + "=" * 60)
    print("🔍 3. ПОИСК ТЕСТОВ В ПРОЕКТЕ")
    print("=" * 60)

    tests_dir = Path("tests")

    if not tests_dir.exists():
        print(f"❌ Папка 'tests' не найдена в {tests_dir.absolute()}")
        input("\n📌 Нажми Enter для продолжения...")
        return

    test_files = list(tests_dir.glob("test_*.py"))

    if not test_files:
        print("❌ Файлы с тестами (test_*.py) не найдены в папке tests/")
        input("\n📌 Нажми Enter для продолжения...")
        return

    print(f"\n📁 Найдено {len(test_files)} файлов с тестами:\n")

    for i, file in enumerate(test_files, 1):
        with open(file, 'r', encoding='utf-8') as f:
            line_count = len(f.readlines())
        print(f"   {i}. {file.name} ({line_count} строк)")

    print("\n   0. Назад")

    choice = input(f"\n👉 Выбери файл с тестами (1-{len(test_files)}): ")

    if choice == "0" or not choice:
        return

    try:
        idx = int(choice) - 1
        if 0 <= idx < len(test_files):
            selected_file = test_files[idx]
            with open(selected_file, 'r', encoding='utf-8') as f:
                last_generated_tests = f.read()

            print(f"\n✅ ТЕСТЫ ЗАГРУЖЕНЫ из {selected_file.name}")
            print(f"📏 Размер: {len(last_generated_tests)} символов")
            print("\n📝 Превью загруженных тестов:")
            print("=" * 40)
            print(last_generated_tests[:500] + ("..." if len(last_generated_tests) > 500 else ""))
            print("=" * 40)
        else:
            print("❌ Неверный выбор")
    except ValueError:
        print("❌ Введи число")

    input("\n📌 Нажми Enter для продолжения...")


def record_test_with_codegen():
    """4. Запись теста через Playwright Codegen с автосохранением"""
    global last_generated_tests

    print("\n" + "=" * 60)
    print("🎬 4. ЗАПИСЬ ТЕСТА ЧЕРЕЗ PLAYWRIGHT CODGEN")
    print("=" * 60)

    url = input("🌐 Введи URL сайта (например: labirint.ru): ")
    if not url.startswith("http"):
        url = "https://" + url

    filename = input("📁 Имя файла для сохранения (например: test_login): ")
    if not filename.endswith('.py'):
        filename += '.py'

    filepath = Path("tests") / filename
    filepath.parent.mkdir(exist_ok=True)

    print(f"\n🚀 ЗАПУСК PLAYWRIGHT CODGEN для {url}")
    print("📌 Инструкция:")
    print("   1. Откроется браузер и окно Codegen")
    print("   2. Выполни нужные действия (клики, ввод текста)")
    print("   3. Когда закончишь — закрой браузер")
    print(f"   4. Код автоматически сохранится в {filepath}")
    print("")

    input("👉 Нажми Enter, чтобы запустить Codegen...")

    try:
        subprocess.run([
            "playwright", "codegen",
            "--target", "python",
            "--output", str(filepath),
            url
        ])
        print(f"\n✅ Код сохранён в {filepath}")
    except Exception as e:
        print(f"❌ Ошибка запуска Codegen: {e}")
        print("💡 Убедись, что Playwright установлен: pip install playwright && playwright install")
        input("\n📌 Нажми Enter для продолжения...")
        return

    if filepath.exists():
        with open(filepath, 'r', encoding='utf-8') as f:
            raw_code = f.read()

        print("\n🤖 AI УЛУЧШАЕТ СГЕНЕРИРОВАННЫЙ КОД...")

        prompt = f"""
        Проанализируй и улучши этот сгенерированный Playwright тест:

        {raw_code}

        Требования:
        1. Добавь Page Object паттерн
        2. Добавь ожидания (wait_for_selector)
        3. Добавь осмысленные ассерты (expect)
        4. Оберни в функцию test_...
        5. Добавь логирование

        Выдай ТОЛЬКО итоговый код.
        """

        improved_code = ask_ai(prompt)

        improved_path = Path("tests") / f"improved_{filename}"
        with open(improved_path, 'w', encoding='utf-8') as f:
            f.write(improved_code)

        print(f"\n✅ Улучшенная версия сохранена в {improved_path}")

        last_generated_tests = improved_code
        print("✅ Тест загружен в память для анализа (пункты 11-14)")

        print("\n📝 Превью улучшенного кода:")
        print("=" * 40)
        print(improved_code[:500] + ("..." if len(improved_code) > 500 else ""))
        print("=" * 40)
    else:
        print("❌ Файл не найден после записи!")

    input("\n📌 Нажми Enter для продолжения...")


def analyze_logs():
    """20. Анализ логов Elasticsearch + Kibana + AI"""
    print("\n" + "=" * 60)
    print("📊 20. АНАЛИЗ ЛОГОВ ELASTICSEARCH + KIBANA + AI")
    print("=" * 60)

    try:
        from pipeline.log_integration import LogAnalyzer
        import webbrowser
        import threading

        analyzer = LogAnalyzer()

        print("\n📥 Загрузка логов из Elasticsearch...")
        count = analyzer.fetch_all_logs()

        if count == 0:
            print("❌ Логи не найдены!")
            print("Убедись, что Elasticsearch запущен и логи добавлены:")
            print(
                'curl -X POST "http://localhost:9200/logs-2026.04.12/_doc" -H "Content-Type: application/json" -d "{\\"@timestamp\\":\\"2026-04-12T10:00:00\\",\\"level\\":\\"ERROR\\",\\"service\\":\\"auth-service\\",\\"message\\":\\"Login failed\\"}"')
            input("\n📌 Нажми Enter для продолжения...")
            return

        print("\n🔄 ЗАПУСК ДВУХ ПРОЦЕССОВ ПАРАЛЛЕЛЬНО:")
        print("   🌐 1. Kibana (откроется в браузере)")
        print("   🤖 2. AI анализ логов")

        # Запускаем Kibana в отдельном потоке
        def open_kibana():
            time.sleep(1)
            webbrowser.open("http://localhost:5601")

        kibana_thread = threading.Thread(target=open_kibana)
        kibana_thread.start()

        # AI анализ
        print("\n🤖 AI АНАЛИЗ ЛОГОВ:")
        print("=" * 50)
        result = analyzer.analyze_with_ai()
        print(result)

        # Статистика
        analyzer.print_summary()

        print("\n" + "=" * 60)
        print("✅ ГОТОВО!")
        print("   📊 Kibana открыта в браузере")
        print("   🤖 AI анализ выполнен")
        print("=" * 60)

    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        print("Убедись, что установлен elasticsearch: pip install elasticsearch")
    except Exception as e:
        print(f"❌ Ошибка: {e}")

    input("\n📌 Нажми Enter для продолжения...")


def run_all_checks():
    """6. ЗАПУСТИТЬ ВСЁ — полный пайплайн проверок"""
    global last_generated_tests, current_model_name

    print("\n" + "=" * 60)
    print("🚀 6. ЗАПУСК ПОЛНОГО AI-ПАЙПЛАЙНА")
    print(f"⏰ Время: {datetime.now().strftime('%H:%M:%S')}")
    print(f"🧠 Модель: {current_model_name}")
    print("=" * 60)

    if not last_generated_tests:
        print("\n❌ НЕТ ТЕСТОВ! Сначала выполните 1, 2, 3 или 4")
        input("\n📌 Нажми Enter для продолжения...")
        return

    results = {}

    print("\n" + "━" * 40)
    print("😊 11. ЭМОЦИОНАЛЬНЫЙ АНАЛИЗ")
    print("━" * 40)
    prompt = f"Проанализируй эмоциональную окраску этих тестов:\n{last_generated_tests[:2000]}\nОцени: оптимистичный/пессимистичный/агрессивный/дзен-стиль."
    results["emotional"] = ask_ai(prompt)
    print(results["emotional"])

    print("\n" + "━" * 40)
    print("⏰ 12. ДЕТЕКТОР TIME.SLEEP()")
    print("━" * 40)
    prompt = f"Найди все time.sleep() в этих тестах:\n{last_generated_tests}"
    results["sleep"] = ask_ai(prompt)
    print(results["sleep"])

    print("\n" + "━" * 40)
    print("🔍 13. АНАЛИЗ КАЧЕСТВА КОДА")
    print("━" * 40)
    prompt = f"Проанализируй качество этого кода:\n{last_generated_tests[:2000]}"
    results["quality"] = ask_ai(prompt)
    print(results["quality"])

    print("\n" + "=" * 60)
    print("✅ ПОЛНЫЙ ПАЙПЛАЙН ЗАВЕРШЁН")
    print("=" * 60)

    save = input("\n💾 Сохранить отчёт в файл? (y/n): ").lower()
    if save in ['y', 'yes']:
        filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write(f"AI QA PIPELINE REPORT\nМодель: {current_model_name}\n")
            f.write(f"Время: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 60 + "\n\n")
            f.write("😊 ЭМОЦИОНАЛЬНЫЙ АНАЛИЗ:\n" + results["emotional"] + "\n\n")
            f.write("⏰ ДЕТЕКТОР TIME.SLEEP():\n" + results["sleep"] + "\n\n")
            f.write("🔍 АНАЛИЗ КАЧЕСТВА КОДА:\n" + results["quality"] + "\n\n")
        print(f"✅ Отчёт сохранен в {filename}")

    input("\n📌 Нажми Enter для продолжения...")


def generate_tests():
    """1. Сгенерировать тесты через AI"""
    global last_generated_tests, current_model_name

    print("\n" + "=" * 60)
    print("✨ 1. ГЕНЕРАЦИЯ ТЕСТОВ ЧЕРЕЗ AI")
    print("=" * 60)
    feature = input("📝 Какие фичи покрыть? (Enter для стандартных): ")
    print(f"🤖 ГЕНЕРАЦИЯ через {current_model_name}...")
    print("=" * 60)

    prompt = f"""
    Сгенерируй 5 тестов на Python + Playwright + Pytest.
    Фичи: {feature if feature else 'авторизация, корзина, оформление заказа'}
    Выдай ТОЛЬКО код тестов.
    """
    result = ask_ai(prompt)
    last_generated_tests = result
    print(result)
    print("\n✅ ТЕСТЫ СОХРАНЕНЫ В ПАМЯТЬ!")

    save = input("\n💾 Сохранить тесты в файл? (y/n): ").lower()
    if save in ['y', 'yes']:
        filename = input("📁 Имя файла (например: my_tests.py): ")
        if not filename.endswith('.py'):
            filename += '.py'
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f"✅ Сохранено в {filename}")

    input("\n📌 Нажми Enter для продолжения...")


def load_tests_from_file():
    """2. Загрузить тесты из файла"""
    global last_generated_tests

    print("\n" + "=" * 60)
    print("📂 2. ЗАГРУЗКА ТЕСТОВ ИЗ ФАЙЛА")
    print("=" * 60)
    filename = input("📁 Имя файла (например: my_tests.py): ")
    filepath = Path(filename)

    if not filepath.exists():
        print(f"❌ Файл {filename} не найден!")
        input("\n📌 Нажми Enter для продолжения...")
        return

    with open(filepath, 'r', encoding='utf-8') as f:
        last_generated_tests = f.read()

    print(f"\n✅ ТЕСТЫ ЗАГРУЖЕНЫ из {filename}")
    print(f"📏 Размер: {len(last_generated_tests)} символов")
    print("\n📝 Превью:\n" + "=" * 40)
    print(last_generated_tests[:500] + ("..." if len(last_generated_tests) > 500 else ""))
    print("=" * 40)
    input("\n📌 Нажми Enter для продолжения...")


def reset_tests():
    """5. Сбросить тесты"""
    global last_generated_tests
    last_generated_tests = ""
    print("\n🔄 5. ТЕСТЫ СБРОШЕНЫ")
    input("\n📌 Нажми Enter для продолжения...")


def check_tests():
    if not last_generated_tests:
        print("\n❌ НЕТ ТЕСТОВ! Сначала выполните 1, 2, 3 или 4")
        input("\n📌 Нажми Enter для продолжения...")
        return False
    return True


def review_page_objects():
    from gemini.qa_assistant import review_all_page_objects
    print("\n" + "=" * 60)
    print("🧐 7. РЕВЬЮ PAGE OBJECTS")
    print("=" * 60)
    print(review_all_page_objects())


def review_tests():
    from gemini.qa_assistant import review_tests
    print("\n" + "=" * 60)
    print("🧪 8. РЕВЬЮ ТЕСТОВ")
    print("=" * 60)
    print(review_tests())


def optimize_selectors():
    from gemini.qa_assistant import optimize_selectors
    print("\n" + "=" * 60)
    print("🎯 9. ОПТИМИЗАЦИЯ СЕЛЕКТОРОВ")
    print("=" * 60)
    print(optimize_selectors())


def improve_conftest():
    from gemini.qa_assistant import generate_conftest_improvements
    print("\n" + "=" * 60)
    print("📝 10. УЛУЧШЕНИЕ CONFTEST.PY")
    print("=" * 60)
    print(generate_conftest_improvements())


def emotional_analysis():
    if not check_tests(): return
    print("\n" + "=" * 60)
    print("😊 11. ЭМОЦИОНАЛЬНЫЙ АНАЛИЗ")
    print("=" * 60)
    prompt = f"Проанализируй эмоциональную окраску этих тестов:\n{last_generated_tests[:3000]}"
    print(ask_ai(prompt))


def sleep_detector():
    if not check_tests(): return
    print("\n" + "=" * 60)
    print("⏰ 12. ДЕТЕКТОР TIME.SLEEP()")
    print("=" * 60)
    prompt = f"Найди все time.sleep() в этих тестах:\n{last_generated_tests}"
    print(ask_ai(prompt))


def quality_analysis():
    if not check_tests(): return
    print("\n" + "=" * 60)
    print("🔍 13. АНАЛИЗ КАЧЕСТВА КОДА")
    print("=" * 60)
    prompt = f"Проанализируй качество этого кода, найди проблемы и предложи улучшения:\n{last_generated_tests[:3000]}"
    print(ask_ai(prompt))


def diagnose_failed():
    if not check_tests(): return
    from gemini.qa_assistant import diagnose_failed_test
    print("\n" + "=" * 60)
    print("🔧 14. ДИАГНОСТИКА УПАВШЕГО ТЕСТА")
    print("=" * 60)
    error = input("🐞 Введи текст ошибки: ")
    print(diagnose_failed_test(error))


def compare_models():
    print("\n" + "=" * 60)
    print("🤖 15. СРАВНЕНИЕ МОДЕЛЕЙ")
    print("=" * 60)
    prompt = input("📝 Введи промпт: ")

    for name, mtype in [("Gemini", "gemini"), ("Mistral", "mistral_api"), ("Ollama", "ollama")]:
        print(f"\n🔄 {name}...")
        old_model = current_model
        current_model = mtype
        response = ask_ai(prompt)
        print(f"📝 {response[:300]}")
        current_model = old_model


def show_meme():
    from pipeline.bug_reporter import get_meme_for_error
    print("\n" + "=" * 60)
    print("🎭 16. МЕМ-ГЕНЕРАТОР")
    print("=" * 60)
    error = input("🐞 Текст ошибки (Enter для демо): ")
    if not error:
        error = "Тест упал с timeout ошибкой"
    print(f"\n🎭 {get_meme_for_error(error)}")


def show_token_stats():
    print("\n" + "=" * 60)
    print("📊 17. СТАТИСТИКА ТОКЕНОВ")
    print("=" * 60)
    print("Функция в разработке.")


def chaos_generator():
    from google import genai
    from gemini.config import GEMINI_API_KEY, MODEL_NAME
    client = genai.Client(api_key=GEMINI_API_KEY)
    print("\n" + "=" * 60)
    print("💥 18. ГЕНЕРАТОР ТЕСТОВЫХ КАТАСТРОФ")
    print("=" * 60)
    feature = input("💡 Опиши фичу: ")
    prompt = f"Придумай 5 способов сломать тест для фичи: '{feature}'"
    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    print(response.text)


if __name__ == "__main__":
    while True:
        clear_screen()
        show_menu()
        choice = input("👉 Выбери опцию (0-20): ").strip()

        if choice == "1":
            generate_tests()
        elif choice == "2":
            load_tests_from_file()
        elif choice == "3":
            find_tests_in_project()
        elif choice == "4":
            record_test_with_codegen()
        elif choice == "5":
            reset_tests()
        elif choice == "6":
            run_all_checks()
        elif choice == "7":
            review_page_objects()
        elif choice == "8":
            review_tests()
        elif choice == "9":
            optimize_selectors()
        elif choice == "10":
            improve_conftest()
        elif choice == "11":
            emotional_analysis()
        elif choice == "12":
            sleep_detector()
        elif choice == "13":
            quality_analysis()
        elif choice == "14":
            diagnose_failed()
        elif choice == "15":
            compare_models()
        elif choice == "16":
            show_meme()
        elif choice == "17":
            show_token_stats()
        elif choice == "18":
            chaos_generator()
        elif choice == "19":
            switch_model()
        elif choice == "20":
            analyze_logs()
        elif choice == "0":
            print("👋 До свидания, Юрий!")
            break
        else:
            print("❌ Неверный выбор. Введите число от 0 до 20")
            input("\n📌 Нажми Enter для продолжения...")