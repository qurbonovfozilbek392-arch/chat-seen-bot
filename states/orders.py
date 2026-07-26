from aiogram.fsm.state import (
    State,
    StatesGroup,
)


class OrderSearchState(StatesGroup):
    waiting_for_query = State()
