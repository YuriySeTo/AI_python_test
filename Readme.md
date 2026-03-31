# Проект автоматизации тестирования SauceDemo на Playwright

Этот проект содержит автоматизированные end-to-end тесты для сайта [SauceDemo](https://www.saucedemo.com). Он создан с использованием Python, Playwright, Pytest и Allure для генерации отчетов.

## 🚀 Стек технологий

- **Язык:** Python 3.8+
- **Фреймворк для тестирования:** [Playwright](https://playwright.dev/python/)
- **Тест-раннер:** [Pytest](https://docs.pytest.org/)
- **Отчетность:** [Allure](https://allurereport.org/)
- **Паттерн проектирования:** Page Object Model (POM)

## 🏗️ Структура проекта

Проект имеет стандартную структуру для масштабируемости и удобства поддержки:

```
.
├── pages/                # Модели Page Object
│   ├── base_page.py      # Базовая страница с общими методами
│   ├── cart_page.py      # Page Object для корзины
│   ├── checkout_pages.py # Page Object для процесса оформления заказа
│   ├── inventory_page.py # Page Object для страницы каталога
│   └── login_page.py     # Page Object для страницы входа
├── tests/                # Тестовые наборы
│   ├── conftest.py       # Фикстуры Pytest (например, данные пользователей)
│   └── test_saucedemo.py # Все тест-кейсы для SauceDemo
├── utils/                # Вспомогательные модули
│   └── logger.py         # Конфигурация логгера
├── .gitignore            # Указывает файлы, которые Git должен игнорировать
├── Readme.md             # Этот файл
└── requirements.txt      # Зависимости проекта
```

## ⚙️ Установка и настройка

1.  **Клонируйте репозиторий:**
    ```bash
    git clone <URL-репозитория>
    cd <директория-проекта>
    ```

2.  **Создайте и активируйте виртуальное окружение (рекомендуется):**
    ```bash
    # Для Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Для macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Установите зависимости:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Установите браузеры для Playwright:**
    Эта команда загрузит бинарные файлы браузеров (Chromium, Firefox, WebKit), необходимые для работы Playwright.
    ```bash
    playwright install
    ```

## ▶️ Запуск тестов

Для запуска тестов и создания результатов для Allure выполните следующую команду в корне проекта:

```bash
pytest --alluredir=allure-results
```

- `pytest`: Находит и запускает тесты.
- `--alluredir=allure-results`: Указывает директорию для сохранения "сырых" результатов Allure.

## 📊 Создание отчета Allure

После запуска тестов вы можете сгенерировать и просмотреть HTML-отчет.

1.  **Сгенерируйте и откройте отчет:**
    Эта команда откроет отчет в вашем браузере по умолчанию.
    ```bash
    allure serve allure-results
    ```

2.  **Чтобы остановить сервер**, нажмите `Ctrl+C` в терминале.

Вам необходимо установить Allure на вашу машину. Если у вас его нет, обратитесь к официальной документации за [инструкциями по установке Allure](https://allurereport.org/docs/gettingstarted-installation/).
