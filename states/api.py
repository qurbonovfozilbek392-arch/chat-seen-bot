from aiogram.fsm.state import State, StatesGroup


class ApiState(StatesGroup):
    waiting_url = State()
    waiting_key = State()

    waiting_service_price = State()
    waiting_service_name = State()
    waiting_service_sort = State()
    waiting_service_description = State()

    waiting_service_id = State()   # ← qo'shing

    confirm_save = State()

    edit_url = State()
    edit_key = State()
