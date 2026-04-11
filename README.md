# 🤖 AI-Driven QA Pipeline

[![AI QA Pipeline](https://github.com/YuriySeTo/AI_python_test/actions/workflows/qa_pipeline.yml/badge.svg)](https://github.com/YuriySeTo/AI_python_test/actions/workflows/qa_pipeline.yml)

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

### 3. Анализ тестов

😊 Эмоциональный анализ

⏰ Детектор time.sleep()

🔍 Анализ качества кода

🔧 Диагностика упавшего теста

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

Компонент	Технология

Язык программирования	Python 3.12

Фреймворк тестирования	Playwright + Pytest

AI-модели	Gemini API, Mistral API, Ollama (локально)

Отчётность	Allure (интеграция)

Статический анализ	pylint, flake8

Формат артефактов	JSON, TXT

---

## 📁 Структура проекта

- **AI_python_test/**
  - **gemini/**
    - menu.py, qa_assistant.py, config.py, model_switcher.py, model_comparator.py
  - **pipeline/**
    - main.py, pii_guard.py, test_generator.py, code_checker.py, allure_integration.py, bug_reporter.py
  - **pages/**
    - base_page.py, login_page.py, inventory_page.py, cart_page.py, checkout_pages.py
  - **tests/**
    - conftest.py, test_saucedemo.py, improved_*.py
  - **utils/**
    - logger.py
  - **artifacts/**
    - test_cases.json, code_review.txt, bug_report.json, qa_summary.txt, pylint_report.txt, flake8_report.txt
  - **input/**
    - checklist.txt
  - **.github/workflows/**
    - qa_pipeline.yml
  - requirements.txt, README.md, .gitignore

---

## 🚀 Установка и запуск

### 1. Клонирование репозитория

git clone https://github.com/YuriySeTo/AI_python_test.git
cd AI_python_test

### 2. Установка зависимостей

pip install -r requirements.txt
playwright install

### 3. Настройка API ключей

Отредактируй `gemini/config.py`:
GEMINI_API_KEY = "AIzaSy..."
MISTRAL_API_KEY = "..."

### 4. Запуск меню

python -m gemini.menu

---

## 🎮 Управление (меню)

Меню содержит 20 пунктов (0-19):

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
| 0 | 🚪 Выход |

---

## 🔄 Переключение AI-моделей

| Модель | Тип | Требования |
|--------|-----|------------|
| ☁️ Gemini | Облачная | API ключ, интернет |
| ☁️ Mistral API | Облачная | API ключ, интернет |
| 🖥️ Ollama | Локальная | `ollama pull mistral` |

---

## 📊 Формируемые артефакты

| Артефакт | Путь | Описание |
|----------|------|-----------|
| JSON тест-кейсы | `artifacts/test_cases.json` | Структурированные тест-кейсы |
| Отчёт линтинга | `artifacts/pylint_report.txt` | Результаты pylint |
| Баг-репорт | `artifacts/bug_report.json` | JSON с мемами |
| QA Summary | `artifacts/qa_summary.txt` | Краткая сводка |
| Allure отчёт | `allure-report/index.html` | Визуальный отчёт |

---

## 🎥 Сценарий демонстрации на защите

### Быстрый сценарий (5 минут)

python -m gemini.menu

1 → генерация тестов для "авторизация, корзина"

11 → эмоциональный анализ

12 → детектор time.sleep

13 → анализ качества кода

5 → сброс тестов

4 → запись теста через Codegen (labirint.ru)

19 → смена модели на Ollama

15 → сравнение моделей

0 → выход

### Полный пайплайн (одной кнопкой)

3 → найти тесты в проекте

6 → запустить всё

---

## ⚙️ CI/CD (GitHub Actions)

В проекте настроен автоматический пайплайн с использованием GitHub Actions.

### Что происходит при каждом push:

- Установка зависимостей (Python 3.12, Playwright)
- Линтинг кода (flake8, pylint)
- Генерация JSON-тест-кейсов из чек-листа
- Запуск Playwright тестов
- Сохранение артефактов (логи, отчёты)

### Статус последнего запуска:

![CI/CD Status](https://github.com/YuriySeTo/AI_python_test/actions/workflows/qa_pipeline.yml/badge.svg)

### Как посмотреть результаты:

1. Перейди на вкладку **Actions** репозитория
2. Выбери последний workflow `AI QA Pipeline`
3. Нажми на `test` → увидишь логи выполнения
4. Внизу страницы скачай артефакты (отчёты, логи)

### Секреты для API (опционально):

Для работы AI-функций в CI добавь в GitHub Secrets:
- `GEMINI_API_KEY` — ключ Gemini API
- `MISTRAL_API_KEY` — ключ Mistral API

---

## 🔧 Требования к системе

Python 3.10+

ОЗУ: 8 ГБ (для локальных моделей Ollama)

Диск: 500 МБ + ~4 ГБ для моделей Ollama

ОС: Windows / Linux / macOS

---

## 📝 Примечания

При первом запуске Ollama модели могут загружаться до 5 минут (таймаут 300 сек)

Для работы Codegen требуется установленный Playwright и браузеры (playwright install)

API ключи Gemini и Mistral можно получить бесплатно

---
## 📊 Allure отчёт

![Allure Report](screenshots/allure.png)

В проекте настроена интеграция с Allure Report. Отчёт визуализирует результаты тестирования.
---

## 👨‍💻 Автор

Юрий Томышев

---

## 📄 Лицензия

Проект выполнен в рамках курсовой работы. Все права защищены.
