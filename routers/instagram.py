from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from utils.keyboards import main_menu_keyboard, cancel_keyboard

router = Router()

@router.message(F.text)
async def process_instagram(message: types.Message, state: FSMContext):
    current_state = await state.get_state()
    if current_state != "waiting_instagram_url":
        return
    
    await message.answer("⏳ Обрабатываю...")
    await message.answer("⚠️ Instagram загрузчик в разработке. Попробуй YouTube!")
    await state.clear()
    await message.answer("📱 <b>Что делаем дальше?</b>", reply_markup=main_menu_keyboard(), parse_mode="HTML")