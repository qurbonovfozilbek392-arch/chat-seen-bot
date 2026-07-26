from aiogram import Router

from .add import router as add_router
from .list import router as list_router
from .detail import router as detail_router
from .status import router as status_router
from .delete import router as delete_router
from .edit import router as edit_router

router = Router()

router.include_router(add_router)
router.include_router(list_router)
router.include_router(detail_router)
router.include_router(status_router)
router.include_router(delete_router)
router.include_router(edit_router)
