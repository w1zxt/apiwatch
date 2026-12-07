# APIWatch

## Русский

Мониторинг указанных HTTP(S) API: статус, задержка, проверка JSON-поля, журнал SQLite и код выхода для cron. Запускается локально, без передачи секретов третьим сторонам.

Python 3.11+. Запуск:

```bash
python -m apiwatch examples/endpoints.json --db checks.db
```

Тесты: `python -m unittest discover -s tests -v`.

## English

Monitor explicitly configured HTTP(S) endpoints: status, latency, JSON field assertion, SQLite history and cron-friendly exit status. Runs locally.

Python 3.11+. Usage:

```bash
python -m apiwatch examples/endpoints.json --db checks.db
```

Tests: `python -m unittest discover -s tests -v`.
