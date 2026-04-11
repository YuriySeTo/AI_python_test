#!/usr/bin/env python3
"""Интеграция с Allure Report"""

import subprocess
import json
from pathlib import Path
from datetime import datetime

from pipeline.config import PROJECT_ROOT, ARTIFACTS_DIR

ALLURE_RESULTS_DIR = PROJECT_ROOT / "allure-results"
ALLURE_REPORT_DIR = PROJECT_ROOT / "allure-report"


def setup_allure():
    """Создаёт папки для Allure"""
    ALLURE_RESULTS_DIR.mkdir(exist_ok=True)
    ALLURE_REPORT_DIR.mkdir(exist_ok=True)
    print(f"📁 Allure results: {ALLURE_RESULTS_DIR}")
    print(f"📁 Allure report: {ALLURE_REPORT_DIR}")


def run_tests_with_allure(test_path: str = "tests/"):
    """
    Запускает тесты с генерацией Allure-результатов
    """
    print("\n🧪 ЗАПУСК ТЕСТОВ С ALLURE")
    print("━" * 40)

    setup_allure()

    cmd = [
        "pytest", test_path,
        f"--alluredir={ALLURE_RESULTS_DIR}",
        "-v",
        "--clean-alluredir"
    ]

    result = subprocess.run(cmd, capture_output=True, text=True, cwd=PROJECT_ROOT)

    # Сохраняем лог
    log_file = ARTIFACTS_DIR / "test_run.log"
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write(result.stdout + result.stderr)

    print(f"📊 Тесты завершены. Результаты в: {ALLURE_RESULTS_DIR}")

    return result.returncode == 0, result.stdout + result.stderr


def generate_allure_report():
    """
    Генерирует HTML-отчёт Allure
    """
    print("\n📊 ГЕНЕРАЦИЯ ALLURE ОТЧЁТА")
    print("━" * 40)

    try:
        result = subprocess.run(
            ["allure", "generate", str(ALLURE_RESULTS_DIR), "-o", str(ALLURE_REPORT_DIR), "--clean"],
            capture_output=True,
            text=True,
            cwd=PROJECT_ROOT
        )

        if result.returncode == 0:
            print(f"✅ Отчёт сгенерирован: {ALLURE_REPORT_DIR}/index.html")
            return True, result.stdout
        else:
            print(f"❌ Ошибка: {result.stderr}")
            return False, result.stderr

    except FileNotFoundError:
        print("❌ Allure не установлен. Установите: https://allurereport.org/docs/install/")
        return False, "Allure not installed"


def get_allure_summary() -> dict:
    """
    Извлекает краткую сводку из Allure-результатов
    """
    summary = {
        "total": 0,
        "passed": 0,
        "failed": 0,
        "broken": 0,
        "skipped": 0,
        "duration": 0
    }

    # Ищем файлы с результатами
    for result_file in ALLURE_RESULTS_DIR.glob("*-result.json"):
        try:
            with open(result_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                summary["total"] += 1
                status = data.get("status", "unknown")
                if status == "passed":
                    summary["passed"] += 1
                elif status == "failed":
                    summary["failed"] += 1
                elif status == "broken":
                    summary["broken"] += 1
                elif status == "skipped":
                    summary["skipped"] += 1

                summary["duration"] += data.get("stop", 0) - data.get("start", 0)
        except:
            pass

    return summary


if __name__ == "__main__":
    setup_allure()
    run_tests_with_allure()
    generate_allure_report()
    print(get_allure_summary())