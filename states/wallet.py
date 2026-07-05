from aiogram.fsm.state import State, StatesGroup


class CreatePinState(StatesGroup):
    create_pin = State()
    confirm_pin = State()


class VerifyPinState(StatesGroup):
    enter_pin = State()


class ChangePinState(StatesGroup):
    old_pin = State()
    new_pin = State()
    confirm_new_pin = State()


class TransferState(StatesGroup):
    wallet_id = State()
    amount = State()
    confirm = State()

class BirthdayState(StatesGroup):
    enter_birth_date = State()

class BirthDateState(StatesGroup):
    enter_birth_date = State()
