from aiogram.fsm.state import State, StatesGroup


class PlatformState(StatesGroup):
    waiting_name = State()
    waiting_icon = State()

    edit_name = State()
    edit_icon = State()

    delete = State()

    sort = State()

    status = State()
