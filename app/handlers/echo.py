from aiogram import Router, types
from aiogram.filters import CommandStart

from app.utils.formatters import format_custom_emoji, format_sticker, is_premium_sticker

router = Router()


@router.message(CommandStart())
async def handle_start(message: types.Message):
    sample_tag = '<tg-emoji emoji-id="5327779391634153863">♾</tg-emoji>'
    await message.answer(
        "Send me a premium sticker or custom emoji. I'll return its ID in monospace.\n\n"
        f"{sample_tag}",
        parse_mode="HTML",
    )


@router.message(lambda m: m.sticker is not None)
async def handle_sticker(message: types.Message):
    sticker = message.sticker
    text = format_sticker(sticker)
    await message.answer(text, parse_mode="HTML")


@router.message(lambda m: bool(m.entities))
async def handle_custom_emoji_in_text(message: types.Message):
    custom_emoji_id = None
    for entity in message.entities:
        if entity.type == "custom_emoji":
            custom_emoji_id = entity.custom_emoji_id
            break

    text = format_custom_emoji(message, custom_emoji_id)
    await message.answer(text, parse_mode="HTML")


@router.message()
async def handle_any(message: types.Message):
    await message.answer(
        "Send me a premium sticker or custom emoji. I'll return its ID in monospace.",
        parse_mode="HTML",
    )
