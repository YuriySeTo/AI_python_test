#!/usr/bin/env python3
"""Интеграция с Elasticsearch/Kibana + AI анализ логов"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from elasticsearch import Elasticsearch
import json
import webbrowser
import time
import threading


class LogAnalyzer:
    def __init__(self, es_host="http://localhost:9200", kibana_url="http://localhost:5601"):
        self.es = Elasticsearch([es_host])
        self.kibana_url = kibana_url
        self.logs = []

    def open_kibana(self):
        """Открывает Kibana в браузере"""
        print("\n🌐 ОТКРЫВАЕМ KIBANA В БРАУЗЕРЕ...")
        time.sleep(1)
        webbrowser.open(self.kibana_url)
        print("   ✅ Kibana открыта! Смотри красивые графики.")

    def fetch_all_logs(self, size=50):
        """Получает все логи из Elasticsearch"""
        query = {
            "query": {"match_all": {}},
            "sort": [{"@timestamp": {"order": "desc"}}],
            "size": size
        }

        try:
            response = self.es.search(index="logs-2026.04.12", body=query)
            self.logs = [hit['_source'] for hit in response['hits']['hits']]
            return len(self.logs)
        except Exception as e:
            print(f"❌ Ошибка Elasticsearch: {e}")
            return 0

    def analyze_with_ai(self):
        """AI анализ логов"""
        if not self.logs:
            return "Нет логов для анализа"

        errors_count = {}
        for log in self.logs:
            service = log.get('service', 'unknown')
            errors_count[service] = errors_count.get(service, 0) + 1

        prompt = f"""
        Проанализируй логи ошибок из Elasticsearch:

        Статистика по сервисам:
        {json.dumps(errors_count, indent=2)}

        Примеры ошибок:
        {json.dumps(self.logs[:3], indent=2, ensure_ascii=False)}

        Ответь кратко:
        1. Какой сервис проблемный?
        2. Какие ошибки самые частые?
        3. Дай 2 рекомендации.
        """

        from gemini.model_switcher import ask
        return ask(prompt)

    def print_summary(self):
        print(f"\n📊 СТАТИСТИКА ЛОГОВ (Elasticsearch):")
        print(f"   Всего ошибок: {len(self.logs)}")
        print("\n   Последние ошибки:")
        for log in self.logs[:5]:
            print(f"   🔴 {log.get('service')}: {log.get('message')[:60]}")


if __name__ == "__main__":
    print("=" * 60)
    print("🚀 ЗАПУСК АНАЛИЗА ЛОГОВ + KIBANA")
    print("=" * 60)

    analyzer = LogAnalyzer()

    # Загружаем логи
    print("\n📥 Загрузка логов из Elasticsearch...")
    count = analyzer.fetch_all_logs()

    if count == 0:
        print("❌ Логи не найдены!")
        sys.exit(1)

    # Параллельный запуск: Kibana в браузере + AI анализ
    print("\n🔄 ЗАПУСК ДВУХ ПРОЦЕССОВ ПАРАЛЛЕЛЬНО:")
    print("   🌐 1. Kibana (откроется в браузере)")
    print("   🤖 2. AI анализ логов")

    # Запускаем Kibana в отдельном потоке
    kibana_thread = threading.Thread(target=analyzer.open_kibana)
    kibana_thread.start()

    # AI анализ выполняется параллельно
    print("\n🤖 AI АНАЛИЗ ЛОГОВ:")
    print("=" * 50)
    result = analyzer.analyze_with_ai()
    print(result)

    # Выводим статистику
    analyzer.print_summary()

    print("\n" + "=" * 60)
    print("✅ ГОТОВО!")
    print("   📊 Kibana открыта в браузере")
    print("   🤖 AI анализ выполнен")
    print("=" * 60)