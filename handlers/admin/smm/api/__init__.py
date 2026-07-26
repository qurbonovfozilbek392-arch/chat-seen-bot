from aiogram import Router

from .add import router as add_router
from .list import router as list_router
from .detail import router as detail_router
from .categories import router as categories_router
from .services import router as services_router
from .service_detail import router as service_detail_router
from .publish import router as publish_router
from .edit import router as edit_router
from .add_service import router as add_service_router
from .delete import router as delete_router
from .services_by_category import router as services_by_category_router

router = Router()

router.include_router(add_router)
router.include_router(list_router)
router.include_router(detail_router)
router.include_router(categories_router)
router.include_router(services_router)
router.include_router(service_detail_router)
router.include_router(publish_router)
router.include_router(edit_router)
router.include_router(add_service_router)
router.include_router(delete_router)
router.include_router(services_by_category_router)
