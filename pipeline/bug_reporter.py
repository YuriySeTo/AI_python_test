import random

# База мемов для разных типов ошибок
MEMES = {
    "timeout": [
        "⏰ It's not a bug, it's a feature... called slow loading",
        "🐢 Мой тест быстрее черепахи... но черепаха доползла",
        "⌛ Timeout? More like time-о-уt...",
        "🦥 Тест уснул и не проснулся"
    ],
    "selector": [
        "🔍 Элемент не найден. Возможно, он в командировке",
        "🎭 Селектор был неправильным с самого начала... как моя первая любовь",
        "🧹 CSS селектор? Больше похоже на CSS suicide selector",
        "👻 Элемент исчез быстрее, чем моя мотивация по понедельникам"
    ],
    "assert": [
        "🤔 Ожидал True, получил False... как в жизни",
        "⚖️ AssertionError: реальность не совпала с ожиданиями",
        "💔 Тест упал. Возможно, ему просто грустно",
        "🎯 Ожидание vs Реальность: мем с двумя девушками"
    ],
    "general": [
        "🐛 It's not a bug, it's an undocumented feature",
        "🔥 This is fine. (c) собака в горящей комнате",
        "🤡 Тест упал, но мы сделали вид, что так и надо",
        "🎪 Добро пожаловать в цирк: тесты падают, разработчики аплодируют",
        "💩 It's not a bug, it's a poop feature"
    ]
}

def get_meme_for_error(error_text: str) -> str:
    """Подбирает мем по тексту ошибки"""
    error_lower = error_text.lower()

    if "timeout" in error_lower or "wait" in error_lower:
        category = "timeout"
    elif "selector" in error_lower or "element" in error_lower or "not found" in error_lower:
        category = "selector"
    elif "assert" in error_lower or "expected" in error_lower:
        category = "assert"
    else:
        category = "general"

    return random.choice(MEMES[category])


#!/usr/bin/env python3
"""Генерация структурированного JSON-баг-репорта"""

import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict

from pipeline.config import BUG_REPORT_FILE, ARTIFACTS_DIR
from gemini.model_switcher import ask  # будем использовать AI для анализа


def parse_failed_tests(log_file: Path) -> List[Dict]:
    """
    Парсит лог тестов и находит упавшие тесты
    """
    failed_tests = []

    if not log_file.exists():
        return failed_tests

    with open(log_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Ищем строки с упавшими тестами
    lines = content.split('\n')
    for i, line in enumerate(lines):
        if 'FAILED' in line or 'FAIL' in line:
            test_name = line.split('::')[-1] if '::' in line else line
            # Ищем контекст ошибки (следующие строки)
            error_context = '\n'.join(lines[i:i + 10])[:500]

            failed_tests.append({
                "test_name": test_name.strip(),
                "error_context": error_context,
                "timestamp": datetime.now().isoformat()
            })

    return failed_tests


def generate_bug_report(failed_tests: List[Dict], use_ai: bool = True) -> Dict:
    """
    Генерирует баг-репорт в формате JSON
    """
    report = {
        "report_id": f"BUG-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
        "generated_at": datetime.now().isoformat(),
        "total_bugs": len(failed_tests),
        "bugs": []
    }

    for i, test in enumerate(failed_tests):
        bug = {
            "id": f"BUG-{i + 1:03d}",
            "title": f"Тест упал: {test['test_name']}",
            "severity": "medium",
            "priority": "medium",
            "status": "open",
            "meme": get_meme_for_error(test['error_context']),
            "steps_to_reproduce": [
                "1. Запустить тестовый пайплайн",
                f"2. Выполнить тест: {test['test_name']}"
            ],
            "actual_result": test['error_context'][:300],
            "expected_result": "Тест должен проходить успешно",
            "environment": {
                "python_version": "3.12",
                "framework": "pytest + playwright"
            },
            "attachments": [],
            "timestamp": test['timestamp']
        }

        # Если используем AI — добавляем умный анализ
        if use_ai:
            try:
                ai_prompt = f"""
                Проанализируй ошибку теста и дай краткий диагноз:

                Тест: {test['test_name']}
                Ошибка: {test['error_context'][:500]}

                Ответь в формате JSON:
                {{
                    "possible_cause": "строка с предположением",
                    "suggested_fix": "строка с исправлением",
                    "ai_confidence": "high/medium/low"
                }}
                """
                ai_analysis = ask(ai_prompt)
                # Пытаемся распарсить JSON из ответа
                try:
                    # Ищем JSON в ответе
                    import re
                    json_match = re.search(r'\{.*\}', ai_analysis, re.DOTALL)
                    if json_match:
                        analysis = json.loads(json_match.group())
                        bug["ai_diagnosis"] = analysis
                except:
                    bug["ai_diagnosis"] = {
                        "possible_cause": "AI анализ временно недоступен",
                        "suggested_fix": "Проверь селекторы и ожидания"
                    }
            except:
                bug["ai_diagnosis"] = {"note": "AI анализ не выполнен"}

        report["bugs"].append(bug)

    # Сохраняем JSON
    with open(BUG_REPORT_FILE, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    return report


def print_bug_summary(report: Dict):
    """
    Красиво выводит сводку по багам
    """
    print("\n🐞 СВОДКА ПО БАГАМ")
    print("━" * 50)
    print(f"📊 Всего багов: {report['total_bugs']}")
    print(f"🆔 ID отчёта: {report['report_id']}")

    for bug in report['bugs']:
        print(f"\n  🔴 {bug['id']}: {bug['title'][:60]}")
        if 'ai_diagnosis' in bug:
            print(f"     🤖 AI диагноз: {bug['ai_diagnosis'].get('possible_cause', 'N/A')[:80]}")


if __name__ == "__main__":
    # Тестовый запуск
    test_failures = [
        {
            "test_name": "test_login_invalid_password",
            "error_context": "AssertionError: Expected 'Epic sadface: Username and password do not match' but got 'Login'",
            "timestamp": datetime.now().isoformat()
        }
    ]

    report = generate_bug_report(test_failures)
    print_bug_summary(report)
    print(f"\n📁 Отчёт сохранён: {BUG_REPORT_FILE}")