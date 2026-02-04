# Telegram Sticker ID Parser (aiogram)

EN: Minimal Telegram bot to fetch sticker `file_id`/`file_unique_id` and premium/custom-emoji sticker `custom_emoji_id` (plus a ready `<tg-emoji ...>` tag).

RU: Минималистичный Telegram-бот, который вытаскивает `file_id`/`file_unique_id` у стикеров и `custom_emoji_id` у премиум/кастом-эмодзи стикеров (плюс готовый тег `<tg-emoji ...>`).

## Setup

1. Create `.env` based on `.env.example` and put your bot token.
2. Install deps:

```bash
pip install -r requirements.txt
```

3. Run:

```bash
python main.py
```

Alternative:

```bash
python -m app
```

## Usage

- Send any sticker: bot replies with `file_id` and `file_unique_id` (monospace, easy to copy).
- Send a premium/custom-emoji sticker: bot also replies with `custom_emoji_id` and a ready `<tg-emoji ...>` tag.
- Send a custom emoji in text: bot replies with the emoji text, its ID, and a ready `<tg-emoji ...>` tag.
