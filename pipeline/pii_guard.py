#!/usr/bin/env python3
"""Модуль для маскировки чувствительных данных (PII)"""

import re
from pathlib import Path

# Паттерны для поиска PII
PII_PATTERNS = {
    "EMAIL": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
    "PHONE": r'\b(?:\+?7|8)?[\s\-]?\(?[0-9]{3}\)?[\s\-]?[0-9]{3}[\s\-]?[0-9]{2}[\s\-]?[0-9]{2}\b',
    "PASSPORT": r'\b\d{4}\s?\d{6}\b',
    "IP_ADDRESS": r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b',
    "CREDIT_CARD": r'\b\d{4}[\s\-]?\d{4}[\s\-]?\d{4}[\s\-]?\d{4}\b'
}


def mask_pii(text: str, show_stats: bool = True) -> tuple:
    """
    Маскирует PII в тексте.
    Возвращает (текст_с_масками, словарь_статистики)
    """
    stats = {key: 0 for key in PII_PATTERNS}
    masked_text = text

    for pii_type, pattern in PII_PATTERNS.items():
        matches = re.findall(pattern, masked_text)
        stats[pii_type] = len(matches)

        # Заменяем каждое вхождение на маску
        for match in matches:
            mask = f"[{pii_type.upper()}_MASKED]"
            masked_text = masked_text.replace(match, mask)

    if show_stats:
        print("\n🕶️ PII GUARD СТАТИСТИКА:")
        print("━" * 40)
        for pii_type, count in stats.items():
            if count > 0:
                emoji = "📧" if pii_type == "EMAIL" else "📞" if pii_type == "PHONE" else "🆔"
                print(f"  {emoji} {pii_type}: {count} вхождений замаскировано")
        if sum(stats.values()) == 0:
            print("  ✅ Чувствительных данных не обнаружено")
        print("━" * 40)

    return masked_text, stats


def mask_file(input_file: Path, output_file: Path = None) -> str:
    """Маскирует PII в файле"""
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    masked_content, stats = mask_pii(content)

    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(masked_content)
        print(f"📁 Замаскированный файл сохранён: {output_file}")

    return masked_content


# Пример использования
if __name__ == "__main__":
    test_text = """
    User email: john.doe@gmail.com
    Phone: +7-999-123-4567
    Passport: 1234 567890
    IP: 192.168.1.1
    """

    print("Исходный текст:")
    print(test_text)
    print("\n" + "=" * 50)

    masked, stats = mask_pii(test_text)
    print("\nЗамаскированный текст:")
    print(masked)