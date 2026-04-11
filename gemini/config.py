import os
from pathlib import Path

# ===== API НАСТРОЙКИ =====
GEMINI_API_KEY = "AIzaSyDcGquBT4wCRYqUuFpuWFfSHuLZJqukhaY"

if not GEMINI_API_KEY:
    raise ValueError("❌ GEMINI_API_KEY не найден! Вставь ключ в config.py")

MODEL_NAME = "gemini-2.0-flash"

# ===== MISTRAL API =====
MISTRAL_API_KEY = "uF891y5SbxmsrExQFk8VnKSH4nVwCwrN"

# ===== ПУТИ К ПРОЕКТУ =====
PROJECT_ROOT = Path(__file__).parent.parent
PAGES_DIR = PROJECT_ROOT / "pages"
TESTS_DIR = PROJECT_ROOT / "tests"
UTILS_DIR = PROJECT_ROOT / "utils"

# Проверка наличия папок
if not PAGES_DIR.exists():
    print(f"⚠️ Внимание: папка pages не найдена по пути {PAGES_DIR}")
if not TESTS_DIR.exists():
    print(f"⚠️ Внимание: папка tests не найдена по пути {TESTS_DIR}")
if not UTILS_DIR.exists():
    print(f"⚠️ Внимание: папка utils не найдена по пути {UTILS_DIR} (не критично)")