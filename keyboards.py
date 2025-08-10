from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from messages import BTN_TEXTS


select_language_kb = InlineKeyboardMarkup(
    inline_keyboard=
    [
        [InlineKeyboardButton(text="Ru 🇷🇺", callback_data="lang_ru"),
         InlineKeyboardButton(text="En 🇺🇸", callback_data="lang_en")]
    ]
)

settings_kb_ru = ReplyKeyboardMarkup(
    keyboard=
    [
        [KeyboardButton(text=BTN_TEXTS["change_lang_btn"].get("ru")),
         KeyboardButton(text=BTN_TEXTS["bot_desc_btn"].get("ru"))],
        [KeyboardButton(text=BTN_TEXTS["back_to_menu_btn"].get("ru"))]
    ],
    resize_keyboard=True
)


main_menu_kb_ru = ReplyKeyboardMarkup(
    keyboard=
    [
        [KeyboardButton(text=BTN_TEXTS["get_last_wish_btn"].get("ru"))],
        [KeyboardButton(text=BTN_TEXTS["settings_btn"].get("ru"))]
    ],
    resize_keyboard=True
)


settings_kb_en = ReplyKeyboardMarkup(
    keyboard=
    [
        [KeyboardButton(text=BTN_TEXTS["change_lang_btn"].get("en")),
         KeyboardButton(text=BTN_TEXTS["bot_desc_btn"].get("en"))],
        [KeyboardButton(text=BTN_TEXTS["back_to_menu_btn"].get("en"))]
    ],
    resize_keyboard=True
)


main_menu_kb_en = ReplyKeyboardMarkup(
    keyboard=
    [
        [KeyboardButton(text=BTN_TEXTS["get_last_wish_btn"].get("en"))],
        [KeyboardButton(text=BTN_TEXTS["settings_btn"].get("en"))]
    ],
    resize_keyboard=True
)

admin_kb_en = ReplyKeyboardMarkup(
    keyboard=
    [
        [KeyboardButton(text=BTN_TEXTS["send_wish_btn"].get("en")),
         KeyboardButton(text=BTN_TEXTS["users_count_btn"].get("en"))]
    ],
    resize_keyboard=True
)

admin_kb_ru = ReplyKeyboardMarkup(
    keyboard=
    [
        [KeyboardButton(text=BTN_TEXTS["send_wish_btn"].get("ru")),
         KeyboardButton(text=BTN_TEXTS["users_count_btn"].get("ru"))]
    ],
    resize_keyboard=True
)


required_channels_kb = InlineKeyboardMarkup(
    inline_keyboard=
    [
        [InlineKeyboardButton(text="Мастерская разработчика 👀", url="https://t.me/code_laba")]
    ]
)
