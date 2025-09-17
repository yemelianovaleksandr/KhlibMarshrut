# ХлібМаршрут — пакет артефактів і GPT-бот

## Структура
```
/artifacts/requirements.md
/marketing/campaign.md
/ba/analysis.md
/qa/tests.md
/bot/main.py
/bot/system_prompt.txt
.env.example
README.md
output.txt
```

## Як запустити бота (консольний варіант)
1. Встановіть Python 3.10+.
2. Створіть та активуйте віртуальне середовище (рекомендовано):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
3. Встановіть залежності:
   ```bash
   pip install openai python-dotenv
   ```
4. Створіть файл `.env` у корені проєкту за зразком `.env.example` і заповніть `OPENAI_API_KEY`.
5. Запустіть бота:
   ```bash
   python bot/main.py
   ```
6. Команди: `/reset` — скинути контекст, `/exit` — вийти.

## Що перевіряти
- **output.txt** дописується після кожної взаємодії.
- Бот відповідає українською, генерує user stories, AC, тест-кейси, API-ескізи.
- JSON-приклади валідні (ключі латиницею), терміни ролей — сталі в усіх файлах.

## Примітки
- Інтеграції з ERP/1С та SMS/Viber/Telegram не входять у поточний реліз.
- Уся документація — українською, JSON-ключі — англійською.
