from aiogram.fsm.state import StatesGroup, State


class WalletAdminState(StatesGroup):
    search_wallet = State()

    add_amount = State()
    remove_amount = State()
    set_amount = State()

    confirm_add = State()
    confirm_remove = State()
    confirm_set = State()
