from aiogram import Router, F, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from utils.keyboards import (
    main_menu_keyboard,
    download_category_keyboard,
    audio_category_keyboard,
    tools_category_keyboard,
    back_to_main_keyboard,
    cancel_keyboard,
)
from states import YouTubeState, QRState

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 <b>Привет! Я мультиинструментальный бот</b>\n\n"
        "Выбери категорию ниже:",
        reply_markup=main_menu_keyboard(),
        parse_mode="HTML"
    )

@router.callback_query(F.data == "menu:main")
async def back_to_main(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "📱 <b>Главное меню</b>\n\nВыбери категорию:",
        reply_markup=main_menu_keyboard(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "category:download")
async def download_category(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "📥 <b>Скачать</b>\n\nВыбери сервис:",
        reply_markup=download_category_keyboard(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "category:audio")
async def audio_category(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "🎵 <b>Аудио</b>\n\nВыбери сервис:",
        reply_markup=audio_category_keyboard(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "category:tools")
async def tools_category(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "🛠 <b>Инструменты</b>\n\nВыбери инструмент:",
        reply_markup=tools_category_keyboard(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "about")
async def about_bot(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "ℹ️ <b>О боте</b>\n\n"
        "🤖 Мультиинструментальный бот\n"
        "📌 Версия: 1.3\n"
        "✅ YouTube Видео и Аудио\n"
        "✅ SoundCloud\n"
        "✅ QR Code генератор",
        reply_markup=back_to_main_keyboard(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "tool:youtube_video")
async def youtube_video_tool(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "🎬 <b>YouTube Видео</b>\n\n"
        "📥 <b>Отправь ссылку на видео:</b>\n\n"
        "Или нажми ❌ для отмены",
        reply_markup=cancel_keyboard(),
        parse_mode="HTML"
    )
    await state.set_state(YouTubeState.waiting_video_url)
    await callback.answer()

@router.callback_query(F.data == "tool:youtube_audio")
async def youtube_audio_tool(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "🎵 <b>YouTube Музыка</b>\n\n"
        "📥 <b>Отправь ссылку на видео/песню:</b>\n\n"
        "Или нажми ❌ для отмены",
        reply_markup=cancel_keyboard(),
        parse_mode="HTML"
    )
    await state.set_state(YouTubeState.waiting_audio_url)
    await callback.answer()

@router.callback_query(F.data == "tool:instagram")
async def instagram_tool(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "📸 <b>Instagram</b>\n\n"
        "📥 <b>Отправь ссылку:</b>\n\n"
        "Или нажми ❌ для отмены",
        reply_markup=cancel_keyboard(),
        parse_mode="HTML"
    )
    await state.set_state("waiting_instagram_url")
    await callback.answer()

@router.callback_query(F.data == "tool:tiktok")
async def tiktok_tool(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "🎬 <b>TikTok</b>\n\n"
        "📥 <b>Отправь ссылку:</b>\n\n"
        "Или нажми ❌ для отмены",
        reply_markup=cancel_keyboard(),
        parse_mode="HTML"
    )
    await state.set_state("waiting_tiktok_url")
    await callback.answer()

@router.callback_query(F.data == "tool:twitter")
async def twitter_tool(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "🐦 <b>Twitter</b>\n\n"
        "📥 <b>Отправь ссылку:</b>\n\n"
        "Или нажми ❌ для отмены",
        reply_markup=cancel_keyboard(),
        parse_mode="HTML"
    )
    await state.set_state("waiting_twitter_url")
    await callback.answer()

@router.callback_query(F.data == "tool:soundcloud")
async def soundcloud_tool(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "☁️ <b>SoundCloud</b>\n\n"
        "📥 <b>Отправь ссылку:</b>\n\n"
        "Или нажми ❌ для отмены",
        reply_markup=cancel_keyboard(),
        parse_mode="HTML"
    )
    await state.set_state("waiting_soundcloud_url")
    await callback.answer()

@router.callback_query(F.data == "tool:qrcode")
async def qrcode_tool(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "🔲 <b>QR Code</b>\n\n"
        "📝 <b>Отправь текст или ссылку:</b>\n\n"
        "Или нажми ❌ для отмены",
        reply_markup=cancel_keyboard(),
        parse_mode="HTML"
    )
    await state.set_state(QRState.waiting_text)
    await callback.answer()

@router.callback_query(F.data == "cancel")
async def cancel_handler(callback: types.CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text(
        "❌ Отменено",
        reply_markup=main_menu_keyboard()
    )
    await callback.answer()