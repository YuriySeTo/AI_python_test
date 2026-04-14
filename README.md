# 🤖 AI-Driven QA Pipeline

[![CI/CD](https://github.com/YuriySeTo/AI_python_test/actions/workflows/qa_pipeline.yml/badge.svg)](https://github.com/YuriySeTo/AI_python_test/actions/workflows/qa_pipeline.yml)

## 📋 О проекте

AI-Driven QA Pipeline — это автоматизированный пайплайн тестирования, интегрирующий
возможности больших языковых моделей (LLM) в процессы тест-дизайна, генерации
автотестов, анализа кода, мониторинга логов и формирования дефектной документации.

Проект выполнен в рамках курсовой работы и демонстрирует современный подход
к автоматизации тестирования с использованием AI и инструментов observability.

---

## 🎯 Основные возможности

### 1. Подготовка тестов
✨ Генерация тестов через AI — создание автотестов по текстовому описанию

📂 Загрузка тестов из файла — импорт существующих тестов

🔍 Авто-поиск тестов в проекте — обнаружение всех test_*.py

🎬 Запись теста через Playwright Codegen + AI улучшение

🔄 Сброс тестов — очистка памяти

🕶️ Маскировка PII — автоматическое обнаружение и скрытие персональных данных (email, телефон, паспорт)

### 2. Анализ кода

🧐 Ревью Page Objects

🧪 Ревью тестов

🎯 Оптимизация селекторов

📝 Улучшение conftest.py

### 3. Анализ тестов

😊 Эмоциональный анализ тестов

⏰ Детектор time.sleep() (поиск опасных задержек)

🔍 Анализ качества кода

🔧 Диагностика упавшего теста

### 4. Мониторинг и логирование

📊 Сбор логов в Elasticsearch

🌐 Визуализация логов в Kibana

🤖 AI анализ логов ошибок

📈 Дашборды и графики в Kibana

### 5. Дополнительные фишки

🤖 Сравнение AI-моделей (Gemini vs Mistral vs Ollama)

🎭 Мем-генератор для баг-репортов

📊 Статистика токенов

💥 Генератор тестовых катастроф

### 6. Быстрые действия

🚀 Запустить всё — полный AI-пайплайн за одну кнопку

### 7. Настройки

🔄 Переключение AI-модели (Gemini / Mistral API / Ollama)

---

## 🛠️ Технологический стек

| Компонент | Технология |
|-----------|------------|
| Язык программирования | Python 3.12 |
| Фреймворк тестирования | Playwright + Pytest |
| AI-модели | Gemini API, Mistral API, Ollama (локально) |
| Логирование и мониторинг | Elasticsearch + Kibana (Docker) |
| Отчётность | Allure (интеграция) |
| Статический анализ | pylint, flake8 |
| CI/CD | GitHub Actions |
| Контейнеризация | Docker Desktop |
| Формат артефактов | JSON, TXT |

---

## 📁 Структура проекта

- **gemini/** — AI-модули
  - menu.py — Главное меню (21 пункт)
  - qa_assistant.py — AI-помощник для QA
  - config.py — Настройки API ключей
  - model_switcher.py — Переключение AI-моделей
  - model_comparator.py — Сравнение моделей

- **pipeline/** — Ядро CI/CD пайплайна
  - main.py — Главный оркестратор
  - pii_guard.py — Маскировка PII
  - test_generator.py — Генерация JSON-тест-кейсов
  - code_checker.py — Линтинг (pylint + flake8)
  - allure_integration.py — Интеграция с Allure
  - bug_reporter.py — Баг-репорты JSON + мемы
  - log_integration.py — Интеграция с Elasticsearch/Kibana

- **pages/** — Page Objects
  - base_page.py, login_page.py, inventory_page.py, cart_page.py, checkout_pages.py

- **tests/** — Автотесты
  - conftest.py, test_saucedemo.py, improved_*.py

- **utils/** — Утилиты
  - logger.py

- **artifacts/** — Артефакты
  - test_cases.json, code_review.txt, bug_report.json, qa_summary.txt, pylint_report.txt, flake8_report.txt

- **input/** — Входные данные
  - checklist.txt

- **screenshots/** — Скриншоты для README
  - allure.png, kibana_logs.png

- **.github/workflows/** — CI/CD
  - qa_pipeline.yml

- requirements.txt, README.md, .gitignore

---

## 🚀 Установка и запуск

### 1. Клонирование репозитория

git clone https://github.com/YuriySeTo/AI_python_test.git

cd AI_python_test

### 2. Установка зависистей

pip install -r requirements.txt

playwright install

### 3. Настройка API ключей

Отредактируй `gemini/config.py`:
GEMINI_API_KEY = "AIzaSy..."
MISTRAL_API_KEY = "..."

### 4. Запуск Elasticsearch и Kibana (Docker)

docker run -d --name elasticsearch -p 9200:9200 -p 9300:9300 -e "discovery.type=single-node" -e "xpack.security.enabled=false" docker.elastic.co/elasticsearch/elasticsearch:8.11.0

docker run -d --name kibana -p 5601:5601 --link elasticsearch:elasticsearch docker.elastic.co/kibana/kibana:8.11.0

### 5. Запуск меню

python -m gemini.menu

---

## 🎮 Управление (меню)

Меню содержит 21 пункт (0-20):

| Номер | Функция |
|:-----:|---------|
| 1 | ✨ Сгенерировать тесты (через AI) |
| 2 | 📂 Загрузить тесты из файла |
| 3 | 🔍 Найти тесты в проекте (авто-поиск) |
| 4 | 🎬 Записать тест через Playwright Codegen |
| 5 | 🔄 Сбросить тесты |
| 6 | 🚀 Запустить всё (полный пайплайн) |
| 7 | 🧐 Ревью Page Objects |
| 8 | 🧪 Ревью тестов |
| 9 | 🎯 Оптимизация селекторов |
| 10 | 📝 Улучшить conftest.py |
| 11 | 😊 Эмоциональный анализ |
| 12 | ⏰ Детектор time.sleep() |
| 13 | 🔍 Анализ качества кода |
| 14 | 🔧 Диагностика упавшего теста |
| 15 | 🤖 Сравнить модели |
| 16 | 🎭 Мем-генератор |
| 17 | 📊 Статистика токенов |
| 18 | 💥 Генератор тестовых катастроф |
| 19 | 🔄 Сменить AI-модель |
| 20 | 📊 Анализ логов Elasticsearch + Kibana + AI |
| 0 | 🚪 Выход |

---

## 🔄 Переключение AI-моделей

| Модель | Тип | Требования |
|--------|-----|------------|
| ☁️ Gemini | Облачная | API ключ, интернет |
| ☁️ Mistral API | Облачная | API ключ, интернет |
| 🖥️ Ollama | Локальная | `ollama pull mistral` |

---

## 📊 Мониторинг и визуализация логов

### Архитектура решения

Логи ошибок собираются в Elasticsearch (индексация и хранение)

Kibana подключается к Elasticsearch и визуализирует логи

AI (Gemini/Mistral/Ollama) анализирует логи и выдаёт рекомендации

### Как это работает

При запуске пункта меню **20** происходит:

🌐 Открывается Kibana в браузере — визуализация логов с графиками

🤖 AI параллельно анализирует логи ошибок

📊 Выводится статистика по сервисам и рекомендации

### Kibana визуализация

![Kibana Logs](screenshots/kibana_logs.png)

Логи ошибок визуализируются в Kibana с возможностью фильтрации по времени, сервисам и типу ошибок.

### AI анализ логов (пример)

📊 Статистика логов:
Всего ошибок: 6

auth-service: 2 ошибок (Login failed)

cart-service: 2 ошибок (Timeout)

payment-service: 2 ошибок (Payment gateway timeout)

🤖 AI РЕКОМЕНДАЦИИ:

auth-service: проверить доступность базы данных пользователей

cart-service: увеличить таймауты, добавить ретраи

payment-service: настроить алерты при недоступности шлюза

### Запуск анализа логов

python -m gemini.menu
Выбери опцию 20

### Allure отчёт

![Allure Report](screenshots/allure.png)

Allure формирует визуальный отчёт о прохождении тестов: количество пройденных/упавших тестов, время выполнения, графики.

## ⚙️ CI/CD (GitHub Actions)

В проекте настроен автоматический пайплайн с использованием GitHub Actions.

### Что происходит при каждом push:

- Установка зависимостей (Python 3.12, Playwright)
- Линтинг кода (flake8, pylint)
- Генерация JSON-тест-кейсов из чек-листа
- Запуск Playwright тестов
- Сохранение артефактов (логи, отчёты)

---

## 🎥 Сценарий демонстрации на защите

### Быстрый сценарий (5 минут)

1. python -m gemini.menu
2. 1 → генерация тестов для "авторизация, корзина"
3. 11 → эмоциональный анализ
4. 12 → детектор time.sleep
5. 13 → анализ качества кода
6. 5 → сброс тестов
7. 4 → запись теста через Codegen (labirint.ru)
8. 19 → смена модели на Ollama
9. 15 → сравнение моделей
10. 20 → анализ логов Elasticsearch + Kibana
11. 0 → выход

### Полный пайплайн (одной кнопкой)

3 → найти тесты в проекте

6 → запустить всё

---

## 🔧 Требования к системе

- Python 3.10+
- ОЗУ: 8 ГБ (для локальных моделей Ollama и Docker)
- Диск: 500 МБ + ~4 ГБ для моделей Ollama + ~2 ГБ для Docker образов
- ОС: Windows / Linux / macOS
- Docker Desktop — для запуска Elasticsearch и Kibana (скачать с docker.com)

---

## 📝 Примечания

- При первом запуске Ollama модели могут загружаться до 5 минут (таймаут 300 сек)
- Для работы Codegen требуется установленный Playwright и браузеры (`playwright install`)
- API ключи Gemini и Mistral можно получить бесплатно
- Для работы Elasticsearch и Kibana требуется Docker Desktop

---

## 🤖 Dify-версия

Отдельный репозиторий с пайплайном для Dify: [dify-qa-pipeline](https://github.com/YuriySeTo/dify-qa-pipeline)

**Онлайн-демо:** [https://udify.app/chat/qBltfko2ToZ38pUX](https://udify.app/chat/qBItfkx2ToZ38pUX)

## 👨‍💻 Автор

**Юрий Томышев**  
QA Engineer | LLM Testing & Prompt Engineering

---

## 📄 Лицензия

Проект выполнен в рамках курсовой работы. Все права защищены.