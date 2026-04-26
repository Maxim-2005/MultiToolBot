from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.types import FSInputFile
from utils.keyboards import main_menu_keyboard, cancel_keyboard
from states import YouTubeState
from services.yt_service import download_video, download_audio
import os

router = Router()

@router.message(F.text, YouTubeState.waiting_video_url)
async def process_youtube_video(message: types.Message, state: FSMContext):
    url = message.text.strip()
    
    if "youtube.com" not in url and "youtu.be" not in url:
        await message.answer(
            "❌ Это не ссылка на YouTube\n\n"
            "Отправь правильную ссылку или нажми /start",
            reply_markup=cancel_keyboard()
        )
        return

    wait_msg = await message.answer("⏳ Скачиваю видео...")
    
    try:
        file_path = await download_video(url)
        
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Файл не найден: {file_path}")
        
        file_size = os.path.getsize(file_path)
        
        # Используем FSInputFile вместо open()
        video_file = FSInputFile(file_path)
        
        if file_size <= 50 * 1024 * 1024:
            await message.answer_video(video_file, caption="✅ Видео готово!")
        else:
            await message.answer_document(video_file, caption="✅ Видео (>50MB)")
        
        await wait_msg.delete()
        os.remove(file_path)
        
    except Exception as e:
        await wait_msg.edit_text(f"❌ Ошибка: {str(e)[:200]}")
    
    finally:
        await state.clear()
        await message.answer(
            "📱 <b>Что делаем дальше?</b>",
            reply_markup=main_menu_keyboard(),
            parse_mode="HTML"
        )

@router.message(F.text, YouTubeState.waiting_audio_url)
async def process_youtube_audio(message: types.Message, state: FSMContext):
    url = message.text.strip()
    
    if "youtube.com" not in url and "youtu.be" not in url:
        await message.answer(
            "❌ Это не ссылка на YouTube\n\n"
            "Отправь правильную ссылку или нажми /start",
            reply_markup=cancel_keyboard()
        )
        return

    wait_msg = await message.answer("⏳ Скачиваю аудио...")
    
    try:
        file_path = await download_audio(url)
        
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Файл не найден: {file_path}")
        
        # Используем FSInputFile вместо open()
        audio_file = FSInputFile(file_path)
        
        await message.answer_audio(audio_file, caption="🎵 Аудио готово!")
        await wait_msg.delete()
        os.remove(file_path)
        
    except Exception as e:
        await wait_msg.edit_text(f"❌ Ошибка: {str(e)[:200]}")
    
    finally:
        await state.clear()
        await message.answer(
            "📱 <b>Что делаем дальше?</b>",
            reply_markup=main_menu_keyboard(),
            parse_mode="HTML"
        )