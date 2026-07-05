from aiogram import Router

from handlers.user.birthday_handlers.set_birth_date import router as set_birth_date_router

router = Router()

router.include_router(set_birth_date_router)
