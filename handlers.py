from telegram.ext import CallbackContext
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup

from messages import messages


def start(update: Update, context: CallbackContext):
    update.message.reply_text(
        messages["start"].format(update.message.from_user.full_name),
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[
                [
                    KeyboardButton(text="Bosh Sahifa"),
                    KeyboardButton(text="Mahsulotlar"),
                ]
            ],
            resize_keyboard=True,
        ),
    )


# FAQAT MANA SHU BITTA TO'G'RI FUNKSIYA QOLSIN:
def products_menu(update: Update, context: CallbackContext):
    # Linkli tugmalar uchun alohida InlineKeyboardMarkup yaratamiz
    product_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="👕 Kiyimlar", url="https://uzum.uz/uz/category/kiyim-10014"), 
                InlineKeyboardButton(text="📱 Telefonlar", url="https://uzum.uz/uz/category/smartfonlar-va-telefonlar-10044")
            ],
            [
                InlineKeyboardButton(text="🥤 Ichimliklar", url="https://uzum.uz/uz/category/suv-sharbatlar-ichimliklar-2480"), 
                InlineKeyboardButton(text="🍎 Oziq-ovqat", url="https://uzum.uz/uz/category/oziqovqat-mahsulotlari-1821")
            ]
        ]
    )
    
    # Xabarni o'zi va tagida linkli tugmalarni yuboramiz
    update.message.reply_text(
        text="Mahsulotlar bo'limiga kirdingiz. Quyidagilardan birini tanlang:",
        reply_markup=product_keyboard
    )


def echo_text(update: Update, context: CallbackContext):
    update.message.reply_text(update.message.text)


def echo_photo(update: Update, context: CallbackContext):
    update.message.reply_photo(update.message.photo[-1])


def main_menu(update: Update, context: CallbackContext):
    update.message.reply_text("Bosh sahifaga kirdingiz")


def echo_sticker(update: Update, context: CallbackContext):
    update.message.reply_sticker(update.message.sticker.file_id)
