#!/usr/bin/env python3
"""Настройки пайплайна"""

from pathlib import Path

# Пути
PROJECT_ROOT = Path(__file__).parent.parent
INPUT_DIR = PROJECT_ROOT / "input"
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"  # 👈 ЭТА СТРОЧКА ДОЛЖНА БЫТЬ
TESTS_DIR = PROJECT_ROOT / "tests"
PAGES_DIR = PROJECT_ROOT / "pages"

# Файлы
CHECKLIST_FILE = INPUT_DIR / "checklist.txt"
TEST_CASES_FILE = ARTIFACTS_DIR / "test_cases.json"
CODE_REVIEW_FILE = ARTIFACTS_DIR / "code_review.txt"
BUG_REPORT_FILE = ARTIFACTS_DIR / "bug_report.json"
QA_SUMMARY_FILE = ARTIFACTS_DIR / "qa_summary.txt"
PIPELINE_LOG = ARTIFACTS_DIR / "pipeline.log"

# Убедимся, что папки существуют
for dir_path in [INPUT_DIR, ARTIFACTS_DIR]:
    dir_path.mkdir(exist_ok=True)