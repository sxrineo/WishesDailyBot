from aiogram.fsm.state import State, StatesGroup


class SendWishFsm(StatesGroup):
    ask_for_message_on_ru = State()
    ask_for_message_on_en = State()
    done = State()