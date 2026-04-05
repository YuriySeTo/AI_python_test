import os
from pathlib import Path

# ===== API НАСТРОЙКИ =====
GEMINI_API_KEY = "AIzaSyDcGquBT4wCRYqUuFpuWFfSHuLZJqukhaY"

if not GEMINI_API_KEY:
    raise ValueError("❌ GEMINI_API_KEY не найден! Вставь ключ в config.py")

MODEL_NAME = "gemini-2.0-flash"

# ===== ПУТИ К ПРОЕКТУ =====
PROJECT_ROOT = Path(__file__).parent.parent
PAGES_DIR = PROJECT_ROOT / "pages"
TESTS_DIR = PROJECT_ROOT / "tests"
UTILS_DIR = PROJECT_ROOT / "utils"