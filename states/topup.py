from aiogram.fsm.state import State, StatesGroup


class TopUpState(StatesGroup):
    enter_amount = State()
    upload_receipt = State()
