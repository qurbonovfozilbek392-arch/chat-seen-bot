from aiogram.fsm.state import State, StatesGroup


class WalletAdminState(StatesGroup):
    search_wallet = State()

    add_amount = State()
    remove_amount = State()
    set_amount = State()

    confirm_add = State()
    confirm_remove = State()
    confirm_set = State()

class RequiredChannelState(StatesGroup):
    add_channel = State()
    confirm_add_channel = State()
    delete_channel = State()
