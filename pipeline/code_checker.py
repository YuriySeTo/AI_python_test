#!/usr/bin/env python3
"""Линтинг и проверка code style"""

import subprocess
import sys
from pathlib import Path
from typing import Tuple

from pipeline.config import PROJECT_ROOT, ARTIFACTS_DIR


def run_pylint(target_path: Path = None) -> Tuple[bool, str]:
    """
    Запускает pylint для проверки кода.
    Возвращает (успех_ли, вывод)
    """
    if target_path is None:
        target_path = PROJECT_ROOT / "gemini"

    print("\n🔧 ЛИНТИНГ (pylint)")
    print("━" * 40)

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pylint", str(target_path), "--exit-zero"],
            capture_output=True,
            text=True,
            cwd=PROJECT_ROOT
        )

        output = result.stdout + result.stderr

        # Оценка (обычно в конце "Your code has been rated at X.XX/10")
        score_line = [line for line in output.split('\n') if 'rated at' in line]
        if score_line:
            print(f"📊 {score_line[0]}")

        # Сохраняем отчёт
        report_file = ARTIFACTS_DIR / "pylint_report.txt"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"📁 Отчёт сохранён: {report_file}")

        # Считаем ошибки
        error_count = output.count(': error:')
        warning_count = output.count(': warning:')

        print(f"\n📈 Статистика:")
        print(f"  ❌ Ошибок: {error_count}")
        print(f"  ⚠️ Предупреждений: {warning_count}")

        return error_count == 0, output

    except Exception as e:
        print(f"❌ Ошибка при запуске pylint: {e}")
        return False, str(e)


def run_flake8(target_path: Path = None) -> Tuple[bool, str]:
    """
    Запускает flake8 для быстрой проверки стиля
    """
    if target_path is None:
        target_path = PROJECT_ROOT / "gemini"

    print("\n🧹 ПРОВЕРКА СТИЛЯ (flake8)")
    print("━" * 40)

    try:
        result = subprocess.run(
            [sys.executable, "-m", "flake8", str(target_path), "--max-line-length=120"],
            capture_output=True,
            text=True,
            cwd=PROJECT_ROOT
        )

        output = result.stdout + result.stderr

        if output.strip():
            print(f"⚠️ Найдены замечания по стилю:")
            print(output[:500])  # Показываем первые 500 символов
        else:
            print("✅ Стиль кода отличный!")

        # Сохраняем отчёт
        report_file = ARTIFACTS_DIR / "flake8_report.txt"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(output)

        return len(output.strip()) == 0, output

    except Exception as e:
        print(f"❌ Ошибка при запуске flake8: {e}")
        return False, str(e)


def run_all_checks() -> dict:
    """Запускает все проверки кода"""
    results = {
        "pylint": run_pylint(),
        "flake8": run_flake8()
    }

    print("\n" + "=" * 50)
    print("📊 ИТОГИ ПРОВЕРКИ КОДА")
    print("━" * 40)

    all_passed = True
    for tool, (passed, _) in results.items():
        status = "✅" if passed else "⚠️"
        print(f"  {status} {tool}: {'OK' if passed else 'Есть замечания'}")
        if not passed:
            all_passed = False

    return {
        "all_passed": all_passed,
        "details": results
    }


if __name__ == "__main__":
    run_all_checks()