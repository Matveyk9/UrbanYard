from aiogram.types import CallbackQuery, FSInputFile
from photos import photos
from keyboards.keyboard_start import get_navigation_keyboard

async def edit_photo_by_index(call: CallbackQuery, index: int):
    photo_data = photos[index]
    photo_file = FSInputFile(photo_data["file"])
    keyboard = get_navigation_keyboard(index)

    await call.message.edit_media(
        media={
            "type": "photo",
            "media": photo_file,
            "caption": photo_data["caption"],
            "parse_mode": "Markdown"
        },
        reply_markup=keyboard.as_markup()
    )
    await call.answer()