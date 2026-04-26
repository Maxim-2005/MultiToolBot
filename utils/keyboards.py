from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

def main_menu_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="📥 Скачать", callback_data="category:download"),
        InlineKeyboardButton(text="🎵 Аудио", callback_data="category:audio"),
    )
    builder.row(
        InlineKeyboardButton(text="🛠 Инструменты", callback_data="category:tools"),
        InlineKeyboardButton(text="ℹ️ О боте", callback_data="about"),
    )
    return builder.as_markup()

def download_category_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="🎬 YouTube Видео", callback_data="tool:youtube_video"),
        InlineKeyboardButton(text="🎵 YouTube Музыка", callback_data="tool:youtube_audio"),
    )
    builder.row(
        InlineKeyboardButton(text="📸 Instagram", callback_data="tool:instagram"),
        InlineKeyboardButton(text="🎬 TikTok", callback_data="tool:tiktok"),
    )
    builder.row(
        InlineKeyboardButton(text="🐦 Twitter", callback_data="tool:twitter"),
    )
    builder.row(
        InlineKeyboardButton(text="🔙 Назад", callback_data="menu:main"),
    )
    return builder.as_markup()

def audio_category_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="☁️ SoundCloud", callback_data="tool:soundcloud"),
        # 🔥 УБРАЛИ VK Music
    )
    builder.row(
        InlineKeyboardButton(text="🔙 Назад", callback_data="menu:main"),
    )
    return builder.as_markup()

def tools_category_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="🔲 QR Code", callback_data="tool:qrcode"),
    )
    builder.row(
        InlineKeyboardButton(text="🔙 Назад", callback_data="menu:main"),
    )
    return builder.as_markup()

def back_to_main_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="🔙 В главное меню", callback_data="menu:main"))
    return builder.as_markup()

def cancel_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text="❌ Отмена", callback_data="cancel"))
    return builder.as_markup()