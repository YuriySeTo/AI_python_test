#!/usr/bin/env python3
"""
AI-driven QA Pipeline - Главный оркестратор
Запускает весь пайплайн от чек-листа до баг-репорта
"""

import sys
from pathlib import Path
from datetime import datetime

# Добавляем корень проекта в путь
sys.path.insert(0, str(Path(__file__).parent.parent))

from pipeline.config import (
    CHECKLIST_FILE, TEST_CASES_FILE, CODE_REVIEW_FILE,
    BUG_REPORT_FILE, QA_SUMMARY_FILE, PIPELINE_LOG, ARTIFACTS_DIR  # 👈 ДОБАВЛЕН ARTIFACTS_DIR
)
from pipeline.pii_guard import mask_file
from pipeline.test_generator import generate_test_cases, load_test_cases
from pipeline.code_checker import run_all_checks
from pipeline.allure_integration import run_tests_with_allure, generate_allure_report, get_allure_summary
from pipeline.bug_reporter import parse_failed_tests, generate_bug_report, print_bug_summary

from gemini.model_switcher import ask, set_model, get_models_menu


def log_message(msg: str, log_file: Path = PIPELINE_LOG):
    """Записывает сообщение в лог"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_file.parent.mkdir(exist_ok=True)
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {msg}\n")
    print(msg)


def visualize_pipeline_stage(stage: str, status: str = "⏳"):
    """Визуализация этапа пайплайна"""
    stages = [
        "📥 CHECKLIST", "🔍 PII", "🧠 GEN", "🔧 LINT", "👁️ REVIEW",
        "🧪 TEST", "📊 ALLURE", "🐞 BUG", "✅ DONE"
    ]

    # Находим индекс текущего этапа
    current_idx = -1
    for i, s in enumerate(stages):
        if s == stage:
            current_idx = i
            break

    # Строим строку
    line = ""
    for i, s in enumerate(stages):
        if i < current_idx:
            line += f"{s}✅ → "
        elif i == current_idx:
            line += f"{s}{status} → "
        else:
            line += f"{s}⏳ → "

    print("\n" + "━" * 80)
    print(line[:-3] if line.endswith("→ ") else line)
    print("━" * 80)


def run_pipeline(use_ai_review: bool = True):
    """
    Запускает полный пайплайн
    """
    print("\n" + "=" * 70)
    print("🚀 ЗАПУСК AI-DRIVEN QA PIPELINE")
    print(f"📅 Время запуска: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)

    # Очищаем лог
    PIPELINE_LOG.parent.mkdir(exist_ok=True)
    with open(PIPELINE_LOG, 'w', encoding='utf-8') as f:
        f.write(f"Pipeline started at {datetime.now()}\n")

    results = {}

    # ===== ЭТАП 1: Проверка чек-листа и PII =====
    visualize_pipeline_stage("📥 CHECKLIST", "✅")
    log_message("\n📋 ШАГ 1: Проверка чек-листа")

    if not CHECKLIST_FILE.exists():
        log_message(f"❌ Чек-лист не найден: {CHECKLIST_FILE}")
        return False

    # Маскируем PII
    visualize_pipeline_stage("🔍 PII", "✅")
    log_message("\n🕶️ ШАГ 2: Маскировка PII")
    masked_content = mask_file(CHECKLIST_FILE, ARTIFACTS_DIR / "checklist_masked.txt")
    results["pii_masked"] = True

    # ===== ЭТАП 2: Генерация тест-кейсов =====
    visualize_pipeline_stage("🧠 GEN", "✅")
    log_message("\n📝 ШАГ 3: Генерация JSON-тест-кейсов")
    test_suite = generate_test_cases()
    results["test_cases_count"] = test_suite["total_test_cases"]

    # ===== ЭТАП 3: AI Code Review =====
    if use_ai_review:
        visualize_pipeline_stage("👁️ REVIEW", "✅")
        log_message("\n🤖 ШАГ 4: AI Code Review")

        from gemini.qa_assistant import review_all_page_objects
        review_result = review_all_page_objects()

        with open(CODE_REVIEW_FILE, 'w', encoding='utf-8') as f:
            f.write(f"AI CODE REVIEW\n")
            f.write(f"Generated: {datetime.now()}\n")
            f.write("=" * 50 + "\n")
            f.write(review_result)
        log_message(f"📁 Результаты ревью сохранены: {CODE_REVIEW_FILE}")
        results["code_review_done"] = True

    # ===== ЭТАП 4: Линтинг =====
    visualize_pipeline_stage("🔧 LINT", "✅")
    log_message("\n🔧 ШАГ 5: Проверка code style")
    lint_results = run_all_checks()
    results["linting"] = lint_results

    # ===== ЭТАП 5: Запуск тестов =====
    visualize_pipeline_stage("🧪 TEST", "✅")
    log_message("\n🧪 ШАГ 6: Запуск автотестов")
    tests_passed, test_output = run_tests_with_allure()
    results["tests_passed"] = tests_passed

    # ===== ЭТАП 6: Allure отчёт =====
    visualize_pipeline_stage("📊 ALLURE", "✅")
    log_message("\n📊 ШАГ 7: Генерация Allure отчёта")
    generate_allure_report()
    allure_summary = get_allure_summary()
    results["allure"] = allure_summary

    # ===== ЭТАП 7: Баг-репорт =====
    visualize_pipeline_stage("🐞 BUG", "✅")
    log_message("\n🐞 ШАГ 8: Генерация баг-репорта")

    log_file = ARTIFACTS_DIR / "test_run.log"
    failed_tests = parse_failed_tests(log_file)
    bug_report = generate_bug_report(failed_tests, use_ai=use_ai_review)
    print_bug_summary(bug_report)
    results["bugs_count"] = bug_report["total_bugs"]

    # ===== ЭТАП 8: AI-анализ результатов =====
    visualize_pipeline_stage("✅ DONE", "✅")
    log_message("\n📊 ШАГ 9: AI-анализ результатов")

    qa_summary = f"""
    📊 QA PIPELINE SUMMARY
    ======================
    📅 Дата: {datetime.now()}

    📋 Тест-кейсов сгенерировано: {results['test_cases_count']}
    🧪 Тестов пройдено: {allure_summary['passed']}/{allure_summary['total']}
    🐞 Багов обнаружено: {results['bugs_count']}

    📈 Allure статистика:
       - Всего тестов: {allure_summary['total']}
       - Пройдено: {allure_summary['passed']}
       - Упало: {allure_summary['failed']}
       - Длительность: {allure_summary['duration'] / 1000:.2f} сек

    🤖 AI Code Review: {'Выполнен' if results.get('code_review_done') else 'Пропущен'}
    🔧 Линтинг: {'Пройден' if results['linting']['all_passed'] else 'Есть замечания'}
    """

    with open(QA_SUMMARY_FILE, 'w', encoding='utf-8') as f:
        f.write(qa_summary)

    print("\n" + qa_summary)

    # Финальный вывод
    print("\n" + "=" * 70)
    print("✅ PIPELINE ЗАВЕРШЁН")
    print(f"📁 Все артефакты сохранены в папке: {ARTIFACTS_DIR}")
    print("=" * 70)

    return results


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--no-ai-review", action="store_true", help="Пропустить AI ревью")
    args = parser.parse_args()

    run_pipeline(use_ai_review=not args.no_ai_review)