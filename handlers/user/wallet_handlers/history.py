from aiogram import Router, F
from aiogram.types import Message

router = Router()


@router.message(F.text == "📜 Tarix")
async def transaction_history(
    message: Message,
):
    await message.answer(
        "🚧 Tranzaksiyalar tarixi tayyorlanmoqda..."
    )
