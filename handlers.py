import asyncio
from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from keyboards import select_language_kb, main_menu_kb_ru, settings_kb_ru, main_menu_kb_en, settings_kb_en,\
    admin_kb_en, admin_kb_ru, required_channels_kb
from db import add_user_to_db, get_user_language, change_user_language, get_users_count, get_all_users_ids, \
    get_last_wish, update_last_wish
from messages import MSGS, BTN_TEXTS
from private_config import admins_ids, bot
from fsm import SendWishFsm

router = Router()


def is_user_admin(tg_id):
    if tg_id in admins_ids:
        return True
    else:
        return False


async def is_user_in_required_channels(user_id: int):
    required_channels_list = ["-1002469271660"]
    for chan in required_channels_list:
        res = await bot.get_chat_member(user_id=user_id, chat_id=chan)
        if res.status not in ["member", "creator"]:
            return False
    return True


@router.message(F.text == "/start")
async def start(message: Message):
    tg_id = message.chat.id
    user_lang = await get_user_language(tg_id)

    if user_lang == "ru":
        await message.answer(MSGS["hello"].get("ru"), reply_markup=main_menu_kb_ru)
        await add_user_to_db(telegram_id=message.chat.id, username=message.chat.username)
        if not await is_user_in_required_channels(message.chat.id):
            await message.answer(MSGS["required_chan"].get("ru"), reply_markup=required_channels_kb)
    else:
        await message.answer(MSGS["hello"].get("en"), reply_markup=main_menu_kb_en)
        await add_user_to_db(telegram_id=message.chat.id, username=message.chat.username)
        if not await is_user_in_required_channels(message.chat.id):
            await message.answer(MSGS["required_chan"].get("en"), reply_markup=required_channels_kb)


@router.message(F.text == "/cancel")
async def cancel_all(message: Message, state: FSMContext):

    user_id = message.chat.id
    user_lang = await get_user_language(user_id)

    await state.clear()

    if user_lang == "ru":
        await message.answer(MSGS["cancel_all"].get("ru"), reply_markup=main_menu_kb_ru)
    else:
        await message.answer(MSGS["cancel_all"].get("en"), reply_markup=main_menu_kb_en)


@router.message(F.text.in_([BTN_TEXTS["back_to_menu_btn"].get("ru"), BTN_TEXTS["back_to_menu_btn"].get("en")]))
async def back_to_menu(message: Message):

    user_id = message.chat.id
    user_lang = await get_user_language(user_id)

    if user_lang == "ru":
        await message.answer(MSGS["cancel_all"].get("ru"), reply_markup=main_menu_kb_ru)
    else:
        await message.answer(MSGS["cancel_all"].get("en"), reply_markup=main_menu_kb_en)


@router.message(F.text == "/admin")
async def get_admin_panel(message: Message):

    user_id = message.chat.id
    user_lang = await get_user_language(user_id)

    if is_user_admin(user_id):
        if user_lang == "ru":
            await message.answer(MSGS["get_adm_panel"].get(user_lang), reply_markup=admin_kb_ru)
        else:
            await message.answer(MSGS["get_adm_panel"].get(user_lang), reply_markup=admin_kb_en)


@router.message(F.text.in_([BTN_TEXTS["bot_desc_btn"].get("ru"), BTN_TEXTS["bot_desc_btn"].get("en")]))
async def send_bot_desc(message: Message):

    user_id = message.chat.id
    user_lang = await get_user_language(user_id)

    if user_lang == "ru":
        await message.answer(MSGS["bot_desc"].get("ru"))
    else:
        await message.answer(MSGS["bot_desc"].get("en"))


@router.message(F.text.in_([BTN_TEXTS["get_last_wish_btn"].get("ru"), BTN_TEXTS["get_last_wish_btn"].get("en")]))
async def send_latest_wish(message: Message):

    user_id = message.chat.id
    user_lang = await get_user_language(user_id)

    if await is_user_in_required_channels(user_id):

        last_wish_ru, last_wish_en = await get_last_wish()

        if user_lang == "ru":
            await message.answer(last_wish_ru)
        else:
            await message.answer(last_wish_en)
    else:
        if user_lang == "ru":
            await message.answer(MSGS["required_chan"].get("ru"), reply_markup=required_channels_kb)
        else:
            await message.answer(MSGS["required_chan"].get("en"), reply_markup=required_channels_kb)


@router.message(F.text.in_([BTN_TEXTS["send_wish_btn"].get("ru"), BTN_TEXTS["send_wish_btn"].get("en")]))
async def start_sending_wish(message: Message, state: FSMContext):
    user_id = message.chat.id

    if is_user_admin(user_id):
        user_lang = await get_user_language(user_id)

        if user_lang == "ru":
            await message.answer(MSGS["ask_for_msg_on_ru"].get("ru"))
            await state.set_state(SendWishFsm.ask_for_message_on_ru)
        else:
            await message.answer(MSGS["ask_for_msg_on_ru"].get("en"))
            await state.set_state(SendWishFsm.ask_for_message_on_ru)


@router.message(SendWishFsm.ask_for_message_on_ru)
async def get_ru_wish(message: Message, state: FSMContext):
    user_id = message.chat.id
    user_lang = await get_user_language(user_id)

    await state.update_data(message_on_ru=message.text)

    if user_lang == "ru":
        await message.answer(MSGS["ask_for_msg_on_en"].get("ru"))
        await state.set_state(SendWishFsm.ask_for_message_on_en)
    else:
        await message.answer(MSGS["ask_for_msg_on_en"].get("en"))
        await state.set_state(SendWishFsm.ask_for_message_on_en)


@router.message(SendWishFsm.ask_for_message_on_en)
async def get_en_wish(message: Message, state: FSMContext):
    user_id = message.chat.id
    user_lang = await get_user_language(user_id)

    await state.update_data(message_on_en=message.text)

    if user_lang == "ru":
        await message.answer(MSGS["get_confirmation"].get("ru"))
        await state.set_state(SendWishFsm.done)
    else:
        await message.answer(MSGS["get_confirmation"].get("en"))
        await state.set_state(SendWishFsm.done)


@router.message(SendWishFsm.done)
async def send_wish(message: Message, state: FSMContext, bot: Bot):

    if message.text == "Да" or message.text == "Yes":

        user_ids = await get_all_users_ids()
        data = await state.get_data()

        await update_last_wish(new_wish_ru=data.get("message_on_ru"), new_wish_en=data.get("message_on_en"))

        for user_id in user_ids:
            cur_user_lang = await get_user_language(user_id)
            if await is_user_in_required_channels(message.chat.id):
                if cur_user_lang == "ru":
                    await bot.send_message(chat_id=user_id, text=data.get("message_on_ru"))
                else:
                    await bot.send_message(chat_id=user_id, text=data.get("message_on_en"))
                await asyncio.sleep(0.5)

    await state.clear()


@router.message(F.text.in_([BTN_TEXTS["users_count_btn"].get("ru"), BTN_TEXTS["users_count_btn"].get("en")]))
async def send_users_count(message: Message):
    user_id = message.chat.id

    if is_user_admin(user_id):
        count = await get_users_count()
        user_lang = await get_user_language(user_id)

        if user_lang == "ru":
            await message.answer(f'{MSGS["users_count"].get("ru")}' + str(count))
        else:
            await message.answer(f'{MSGS["users_count"].get("en")}' + str(count))


@router.message(F.text.in_([BTN_TEXTS["change_lang_btn"].get("ru"), BTN_TEXTS["change_lang_btn"].get("en")]))
async def change_language(message: Message):
    tg_id = message.chat.id
    await message.answer(MSGS["change_lang"][await get_user_language(tg_id)], reply_markup=select_language_kb)


@router.message(F.text.in_([BTN_TEXTS["settings_btn"].get("ru"), BTN_TEXTS["settings_btn"].get("en")]))
async def get_settings_kb(message: Message):
    tg_id = message.chat.id
    user_lang = await get_user_language(tg_id)
    if user_lang == "ru":
        await message.answer(MSGS["get_settings"][user_lang], reply_markup=settings_kb_ru)
    else:
        await message.answer(MSGS["get_settings"][user_lang], reply_markup=settings_kb_en)


@router.callback_query()
async def handle_callbacks(callback_query: CallbackQuery):

    data = callback_query.data
    tg_id = callback_query.message.chat.id

    if data.startswith("lang"):
        lang = data.split("_")[1]
        await change_user_language(telegram_id=tg_id, new_language=lang)
        user_lang = await get_user_language(tg_id)
        if user_lang == "ru":
            await callback_query.message.answer(MSGS["lg_updated"][user_lang], reply_markup=main_menu_kb_ru)
        else:
            await callback_query.message.answer(MSGS["lg_updated"][user_lang], reply_markup=main_menu_kb_en)
    await callback_query.answer()
