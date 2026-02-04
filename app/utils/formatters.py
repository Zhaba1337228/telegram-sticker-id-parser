from html import escape

from aiogram.types import Message


def mono(text: str) -> str:
    return f"<code>{escape(text)}</code>"


def tg_emoji_tag(emoji_id: str, text: str) -> str:
    return f'<tg-emoji emoji-id="{emoji_id}">{text}</tg-emoji>'


def is_premium_sticker(sticker) -> bool:
    if getattr(sticker, "custom_emoji_id", None):
        return True
    if getattr(sticker, "premium_animation", None):
        return True
    if bool(getattr(sticker, "is_premium", False)):
        return True
    return False


def format_custom_emoji(message: Message, emoji_id: str | None) -> str:
    safe_text = message.text or ""
    if emoji_id:
        tg_tag = tg_emoji_tag(emoji_id, safe_text)
        return (
            f"Emoji: {mono(safe_text)}\n"
            f"ID: {mono(emoji_id)}\n"
            f"HTML: {mono(tg_tag)}"
        )
    return f"Emoji: {mono(safe_text)}\nID: {mono('NOT_FOUND')}"


def format_sticker(sticker) -> str:
    parts: list[str] = []
    if getattr(sticker, "custom_emoji_id", None):
        parts.append(f"custom_emoji_id: {mono(sticker.custom_emoji_id)}")
        emoji_text = getattr(sticker, "emoji", "") or ""
        tg_tag = tg_emoji_tag(sticker.custom_emoji_id, emoji_text)
        parts.append(f"HTML: {mono(tg_tag)}")
    parts.append(f"file_id: {mono(sticker.file_id)}")
    parts.append(f"file_unique_id: {mono(sticker.file_unique_id)}")
    return "\n".join(parts)
