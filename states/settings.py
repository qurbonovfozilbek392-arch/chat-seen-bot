from aiogram.fsm.state import StatesGroup, State


class SettingsState(StatesGroup):
    change_min_transfer = State()
    change_min_topup = State()
    change_max_topup = State()

    change_card_number = State()
    change_payment_note = State()

    change_transfer_fee = State()
    change_cashback = State()

    upload_qr = State()
