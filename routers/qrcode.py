from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.types import BufferedInputFile
from utils.keyboards import main_menu_keyboard, cancel_keyboard
from states import QRState
import io
import qrcode

router = Router()

print("✅ QR роутер загружен!")

@router.message(F.text, QRState.waiting_text)
async def process_qrcode(message: types.Message, state: FSMContext):
    print(f"\n🔴 QR ПОЛУЧЕН: {message.text}")
    
    text = message.text.strip()
    if not text:
        await message.answer("⚠️ Текст пустой")
        return
    
    try:
        print("🔴 Генерирую QR...")
        
        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(text)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        
        print("🔴 Отправляю...")
        
        await message.answer_photo(
            photo=BufferedInputFile(img_byte_arr.getvalue(), filename="qrcode.png"),
            caption=f"✅ QR готов!\n\n<code>{text[:100]}</code>",
            parse_mode="HTML"
        )
        
        print("✅ QR отправлен!")
        
    except Exception as e:
        print(f"❌ ОШИБКА QR: {e}")
        import traceback
        traceback.print_exc()
        await message.answer(f"❌ Ошибка: {e}")
    
    await state.clear()
    await message.answer("📱 Меню", reply_markup=main_menu_keyboard())