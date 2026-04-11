#!/usr/bin/env python3
"""Генерация JSON-тест-кейсов из бизнес-чек-листа"""

import json
import re
from pathlib import Path
from typing import List, Dict

from pipeline.config import CHECKLIST_FILE, TEST_CASES_FILE
from pipeline.pii_guard import mask_pii


def parse_checklist(file_path: Path) -> List[Dict]:
    """
    Парсит чек-лист в список требований.
    Формат: "1.1. Описание -> ожидаемый результат"
    """
    requirements = []

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    current_section = "General"

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # Заголовки секций (например, "1. АВТОРИЗАЦИЯ")
        if re.match(r'^\d+\.\s+[А-Я\s]+$', line):
            current_section = line.split('.', 1)[1].strip()
            continue

        # Парсим строки вида "1.1. Описание -> ожидаемый результат"
        match = re.match(r'^(\d+\.\d+)\.\s+(.+?)\s*->\s*(.+)$', line)
        if match:
            req_id = match.group(1)
            description = match.group(2).strip()
            expected = match.group(3).strip()

            requirements.append({
                "id": f"{current_section[:3]}_{req_id}",
                "section": current_section,
                "description": description,
                "expected_result": expected,
                "test_type": "positive" if "успешный" in expected or "добавляется" in expected else "negative",
                "priority": "high" if "авторизация" in current_section.lower() or "оформление" in current_section.lower() else "medium"
            })

    return requirements


def generate_test_cases(checklist_path: Path = CHECKLIST_FILE) -> Dict:
    """
    Генерирует JSON-тест-кейсы из чек-листа
    """
    print("\n📝 ГЕНЕРАЦИЯ ТЕСТ-КЕЙСОВ ИЗ ЧЕК-ЛИСТА")
    print("━" * 50)

    # Проверяем наличие чек-листа
    if not checklist_path.exists():
        raise FileNotFoundError(f"Чек-лист не найден: {checklist_path}")

    # Автоопределение кодировки
    import chardet

    with open(checklist_path, 'rb') as f:
        raw_data = f.read()
        detected = chardet.detect(raw_data)
        encoding = detected['encoding'] if detected['encoding'] else 'utf-8'
        print(f"📄 Определена кодировка файла: {encoding}")

    raw_content = raw_data.decode(encoding)
    masked_content, pii_stats = mask_pii(raw_content, show_stats=False)

    # Парсим требования
    requirements = parse_checklist(checklist_path)
    print(f"📋 Найдено требований: {len(requirements)}")

    # Формируем JSON структуру
    test_suite = {
        "suite_name": "SauceDemo Automated Test Suite",
        "generated_by": "AI-driven QA Pipeline",
        "total_test_cases": len(requirements),
        "pii_masked": sum(pii_stats.values()) > 0,
        "test_cases": []
    }

    for req in requirements:
        test_case = {
            "id": req["id"],
            "title": f"[{req['section']}] {req['description'][:50]}",
            "description": req["description"],
            "expected_result": req["expected_result"],
            "test_type": req["test_type"],
            "priority": req["priority"],
            "preconditions": [],
            "steps": [
                f"1. Открыть страницу {req['section'].lower()}",
                f"2. Выполнить действие: {req['description']}",
                f"3. Проверить результат: {req['expected_result']}"
            ],
            "postconditions": []
        }
        test_suite["test_cases"].append(test_case)

    # Сохраняем JSON
    with open(TEST_CASES_FILE, 'w', encoding='utf-8') as f:
        json.dump(test_suite, f, ensure_ascii=False, indent=2)

    print(f"✅ Сгенерировано {len(requirements)} тест-кейсов")
    print(f"📁 Сохранено в: {TEST_CASES_FILE}")

    return test_suite


def load_test_cases() -> Dict:
    """Загружает сгенерированные тест-кейсы"""
    with open(TEST_CASES_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


if __name__ == "__main__":
    generate_test_cases()