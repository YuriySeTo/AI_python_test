# 🤖 AI-Driven QA Pipeline

## 📋 О проекте

AI-Driven QA Pipeline — это автоматизированный пайплайн тестирования, интегрирующий
возможности больших языковых моделей (LLM) в процессы тест-дизайна, генерации
автотестов, анализа кода и формирования дефектной документации.

Проект выполнен в рамках курсовой работы и демонстрирует современный подход
к автоматизации тестирования с использованием AI.


---

## 🎯 Основные возможности

### 1. Подготовка тестов

✨ Генерация тестов через AI — создание автотестов по текстовому описанию

📂 Загрузка тестов из файла — импорт существующих тестов

🔍 Авто-поиск тестов в проекте — обнаружение всех test_*.py

🎬 Запись теста через Playwright Codegen + AI улучшение

🔄 Сброс тестов — очистка памяти

### 2. Анализ кода

🧐 Ревью Page Objects

🧪 Ревью тестов

🎯 Оптимизация селекторов

📝 Улучшение conftest.py

### 4. Дополнительные фишки

🤖 Сравнение AI-моделей (Gemini vs Mistral vs Ollama)

🎭 Мем-генератор для баг-репортов

📊 Статистика токенов

💥 Генератор тестовых катастроф

### 5. Быстрые действия

🚀 Запустить всё — полный AI-пайплайн за одну кнопку

### 6. Настройки

🔄 Переключение AI-модели (Gemini / Mistral API / Ollama)

---

## 🛠️ Технологический стек

| Компонент | Технология |
|-----------|------------|
| Язык программирования | Python 3.12 |
| Фреймворк тестирования | Playwright + Pytest |
| AI-модели | Gemini API, Mistral API, Ollama (локально) |
| Отчётность | Allure (интеграция) |
| Статический анализ | pylint, flake8 |
| Формат артефактов | JSON, TXT |

---

## 📁 Структура проекта

AI_python_test/
│
├── gemini/ # AI-модули
│ ├── menu.py # Главное меню (20 пунктов)
│ ├── qa_assistant.py # AI-помощник для QA
│ ├── config.py # Настройки API ключей
│ ├── model_switcher.py # Переключение AI-моделей
│ └── model_comparator.py # Сравнение моделей
│
├── pipeline/ # Ядро CI/CD пайплайна
│ ├── main.py # Главный оркестратор
│ ├── pii_guard.py # Маскировка PII
│ ├── test_generator.py # Генерация JSON-тест-кейсов
│ ├── code_checker.py # Линтинг (pylint + flake8)
│ ├── allure_integration.py # Интеграция с Allure
│ └── bug_reporter.py # Баг-репорты JSON + мемы
│
├── pages/ # Page Objects
│ ├── base_page.py
│ ├── login_page.py
│ ├── inventory_page.py
│ ├── cart_page.py
│ └── checkout_pages.py
│
├── tests/ # Автотесты
│ ├── conftest.py
│ ├── test_saucedemo.py
│ └── improved_*.py
│
├── utils/ # Утилиты
│ └── logger.py
│
├── artifacts/ # Артефакты
│ ├── test_cases.json
│ ├── code_review.txt
│ ├── bug_report.json
│ ├── qa_summary.txt
│ ├── pylint_report.txt
│ └── flake8_report.txt
│
├── input/ # Входные данные
│ └── checklist.txt
│
├── .github/workflows/ # CI/CD
│ └── qa_pipeline.yml
│
├── requirements.txt
├── README.md
└── .gitignore


---

## 🚀 Установка и запуск

### 1. Клонирование репозитория:

```bash
git clone https://github.com/YuriySeTo/AI_python_test.git
cd AI_python_test

2. Установка зависимостей:

pip install -r requirements.txt
playwright install

3. Настройка API ключей:

Отредактируй gemini/config.py:
GEMINI_API_KEY = "AIzaSy..."
MISTRAL_API_KEY = "..."

4. Запуск меню:

python -m gemini.menu

🎮 Управление (меню)
Меню содержит 20 пунктов (0-19):

Номер	Функция
1	✨ Сгенерировать тесты (через AI)
2	📂 Загрузить тесты из файла
3	🔍 Найти тесты в проекте (авто-поиск)
4	🎬 Записать тест через Playwright Codegen
5	🔄 Сбросить тесты
6	🚀 Запустить всё (полный пайплайн)
7	🧐 Ревью Page Objects
8	🧪 Ревью тестов
9	🎯 Оптимизация селекторов
10	📝 Улучшить conftest.py
11	😊 Эмоциональный анализ
12	⏰ Детектор time.sleep()
13	🔍 Анализ качества кода
14	🔧 Диагностика упавшего теста
15	🤖 Сравнить модели
16	🎭 Мем-генератор
17	📊 Статистика токенов
18	💥 Генератор тестовых катастроф
19	🔄 Сменить AI-модель
0	🚪 Выход
🔄 Переключение AI-моделей
Модель	Тип	Требования
☁️ Gemini	Облачная	API ключ, интернет
☁️ Mistral API	Облачная	API ключ, интернет
🖥️ Ollama	Локальная	ollama pull mistral
📊 Формируемые артефакты
Артефакт	Путь	Описание
JSON тест-кейсы	artifacts/test_cases.json	Структурированные тест-кейсы
Отчёт линтинга	artifacts/pylint_report.txt	Результаты pylint
Баг-репорт	artifacts/bug_report.json	JSON с мемами
QA Summary	artifacts/qa_summary.txt	Краткая сводка
Allure отчёт	allure-report/index.html	Визуальный отчёт

🎥 Сценарий демонстрации на защите
Быстрый сценарий (5 минут):
1. python -m gemini.menu
2. 1 → генерация тестов для "авторизация, корзина"
3. 11 → эмоциональный анализ
4. 12 → детектор time.sleep
5. 13 → анализ качества кода
6. 5 → сброс тестов
7. 4 → запись теста через Codegen (labirint.ru)
8. 19 → смена модели на Ollama
9. 15 → сравнение моделей
10. 0 → выход

Полный пайплайн (одной кнопкой):
1. 3 → найти тесты в проекте
2. 6 → запустить всё

🔧 Требования к системе:

Python 3.10+
ОЗУ: 8 ГБ (для локальных моделей Ollama)
Диск: 500 МБ + ~4 ГБ для моделей Ollama
ОС: Windows / Linux / macOS

📝 Примечания

- При первом запуске Ollama модели могут загружаться до 5 минут (таймаут 300 сек)
- Для работы Codegen требуется установленный Playwright и браузеры (playwright install)
- API ключи Gemini и Mistral можно получить бесплатно

👨‍💻 Автор
Юрий Томышев
QA Engineer | LLM Testing & Prompt Engineering

📄 Лицензия

Проект выполнен в рамках курсовой работы. Все права защищены.



