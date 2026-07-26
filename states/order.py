from aiogram.fsm.state import State, StatesGroup


class OrderState(StatesGroup):
    waiting_link = State()
    waiting_quantity = State()
    confirm_order = State()

    back_to_service = State()
    back_to_category = State()
