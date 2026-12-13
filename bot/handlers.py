from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from aiogram.filters import Command
from aiogram import Router
from aiogram import F

from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from taxi_api.models import *
from .keyboards import *

class Registration(StatesGroup):
    language = State()
    phone = State()
router = Router()

@router.message(Command('start'))
async def start(message: Message, state: FSMContext):
    await state.set_state(Registration.language)
    await message.answer('Tilni tanlang', reply_markup=get_language_keyboard())


@router.callback_query(Registration.language, F.data.in_(['uz', 'ru', 'en']))
async def select_language(callback: CallbackQuery, state: FSMContext):
    await state.update_data(language=callback.data)
    await state.set_state(Registration.phone)
    await callback.message.answer("Iltimos, o'z telefon raqamingizni yuboring.", reply_markup=get_phone_number_keyboard())
    await callback.answer()

@router.message(Registration.phone, F.contact)
async def get_contact(message: Message, state: FSMContext):

    data = await state.get_data()
    language = data['language']
    if message.contact.user_id != message.from_user.id:
        await message.answer("Iltimos, o'z telefon raqamingizni yuboring.")
        return
    
    contact = message.contact.phone_number

    user, created = await User.objects.aget_or_create(
        telegram_id=message.from_user.id,
        defaults={
            'full_name': message.from_user.full_name,
            'phone': contact,
            'language': language
        }
    )

    if created:
        await message.answer("OnlineTaxiga hush kelibsiz!", reply_markup=ReplyKeyboardRemove())

    else:
        user.phone = contact
        user.language = language
        await user.asave(update_fields=['phone', 'language'])
        await message.answer('Qaytganinggiz bilan!', reply_markup=ReplyKeyboardRemove())
    await state.clear()