import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

# ==========================
# CONFIG
# ==========================

BOT_TOKEN = "8718410395:AAFoUOrd9AeYo5uxnRwoSlr8REoncumPxfg"
ADMIN_ID = 8534582471

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

logging.basicConfig(level=logging.INFO)

# ==========================
# DATABASE
# ==========================

wallets = {}
pending_orders = {}
my_orders = {}
service_data = {}

# ==========================
# MAIN MENU
# ==========================

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📦 New Order")],
        [KeyboardButton(text="💰 Wallet"),
         KeyboardButton(text="🎁 Refer & Earn")],
        [KeyboardButton(text="💳 Add Balance")],
        [KeyboardButton(text="📋 My Orders")],
        [KeyboardButton(text="📞 Support")]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: Message):

    user_id = message.from_user.id

    wallets.setdefault(user_id, 0)
    my_orders.setdefault(user_id, [])
    service_data.pop(user_id, None)

    await message.answer(
        "👋 Welcome to SMM Service Bot",
        reply_markup=main_menu
    )
# ==========================
# PLATFORM MENU
# ==========================

platform_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📸 Instagram")],
        [KeyboardButton(text="📘 Facebook")],
        [KeyboardButton(text="✈️ Telegram")],
        [KeyboardButton(text="🔙 Back")]
    ],
    resize_keyboard=True
)

instagram_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="❤️ Followers")],
        [KeyboardButton(text="👍 Likes")],
        [KeyboardButton(text="👁 Views")],
        [KeyboardButton(text="💬 Comments")],
        [KeyboardButton(text="📤 Share")],
        [KeyboardButton(text="🔁 Repost")],
        [KeyboardButton(text="💾 Save")],
        [KeyboardButton(text="🔙 Back")]
    ],
    resize_keyboard=True
)

facebook_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="👥 Followers")],
        [KeyboardButton(text="👍 Likes")],
        [KeyboardButton(text="👁 Views")],
        [KeyboardButton(text="🔙 Back")]
    ],
    resize_keyboard=True
)

telegram_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="👥 Members")],
        [KeyboardButton(text="👁 Post Views")],
        [KeyboardButton(text="👍 Reactions")],
        [KeyboardButton(text="🗳 Poll Votes")],
        [KeyboardButton(text="🔙 Back")]
    ],
    resize_keyboard=True
)


@dp.message(F.text == "📦 New Order")
async def new_order(message: Message):
    await message.answer(
        "📦 Select Platform",
        reply_markup=platform_menu
    )


@dp.message(F.text == "📸 Instagram")
async def instagram(message: Message):
    await message.answer(
        "📸 Instagram Services",
        reply_markup=instagram_menu
    )


@dp.message(F.text == "📘 Facebook")
async def facebook(message: Message):
    await message.answer(
        "📘 Facebook Services",
        reply_markup=facebook_menu
    )


@dp.message(F.text == "✈️ Telegram")
async def telegram(message: Message):
    await message.answer(
        "✈️ Telegram Services",
        reply_markup=telegram_menu
    )


@dp.message(F.text == "🔙 Back")
async def back(message: Message):
    await message.answer(
        "🏠 Main Menu",
        reply_markup=main_menu
    )
# ================= TELEGRAM MEMBERS =================

@dp.message(F.text == "👥 Members")
async def tg_members(message: Message):
    await message.answer(
        "👥 Telegram Members\n\n"
        "💰 Price: ₹90 / 1000\n"
        "📌 Minimum: 100\n"
        "📌 Maximum: 100000\n\n"
        "🔗 Send Telegram Group/Channel Link:"
    )



# ================= TELEGRAM POST VIEWS =================

@dp.message(F.text == "👁 Post Views")
async def tg_views(message: Message):
    await message.answer(
        "👁 Telegram Post Views\n\n"
        "💰 Price: ₹9 / 1000\n"
        "📌 Minimum: 1000\n"
        "📌 Maximum: 1000000\n\n"
        "🔗 Send Telegram Post Link:"
    )
# ================= TELEGRAM REACTIONS =================

@dp.message(F.text == "👍 Reactions")
async def tg_reactions(message: Message):
    await message.answer(
        "👍 Telegram Reactions\n\n"
        "💰 Price: ₹20 / 1000\n"
        "📌 Minimum: 10\n"
        "📌 Maximum: 100000\n\n"
        "🔗 Send Telegram Post Link:"
    )


# ================= TELEGRAM POLL VOTES =================

@dp.message(F.text == "🗳 Poll Votes")
async def tg_poll(message: Message):
    await message.answer(
        "🗳 Telegram Poll Votes\n\n"
        "💰 Price: ₹60 / 1000\n"
        "📌 Minimum: 10\n"
        "📌 Maximum: 20000\n\n"
        "🔗 Send Telegram Poll Link:"
    )
# ==========================
# TELEGRAM ORDER FLOW
# ==========================


@dp.message(lambda message: "t.me/" in message.text.lower())
async def telegram_link(message: Message):

    service_data[message.from_user.id] = {
        "link": message.text,
        "service": "Telegram Members",
        "price_per_1000": 90,
        "min": 100,
        "max": 100000
    }

    await message.answer(
        "👥 Enter Quantity:\n\n"
        "Minimum: 100\n"
        "Maximum: 100000"
    )


@dp.message(F.text.regexp(r"^\d+$"))
async def get_quantity(message: Message):

    user_id = message.from_user.id

    if user_id not in service_data:
        return

    qty = int(message.text)

    minimum = service_data[user_id]["min"]
    maximum = service_data[user_id]["max"]

    if qty < minimum or qty > maximum:
        await message.answer(
            f"❌ Quantity must be between {minimum} and {maximum}."
        )
        return

    service = service_data[user_id]["service"]

    price = (qty * service_data[user_id]["price_per_1000"]) // 1000

    service_data[user_id]["qty"] = qty
    service_data[user_id]["price"] = price

    await message.answer(
        f"✅ Order Summary\n\n"
        f"Service : {service}\n"
        f"Quantity : {qty}\n"
        f"Price : ₹{price}\n\n"
        f"Reply YES to Confirm."
    )
# ==========================
# CONFIRM ORDER
# ==========================

@dp.message(F.text.lower() == "yes")
async def confirm_order(message: Message):

    user_id = message.from_user.id

    if user_id not in service_data:
        await message.answer("❌ No pending order found.")
        return

    price = service_data[user_id]["price"]
    qty = service_data[user_id]["qty"]
    service = service_data[user_id]["service"]
    link = service_data[user_id]["link"]

    balance = wallets.get(user_id, 0)

    if balance < price:
        await message.answer(
            f"❌ Insufficient Balance!\n\n"
            f"Wallet : ₹{balance}\n"
            f"Required : ₹{price}\n\n"
            f"Please click 💳 Add Balance."
        )
        return

    wallets[user_id] -= price

    my_orders[user_id].append({
        "service": service,
        "qty": qty,
        "price": price,
        "link": link
    })

    await bot.send_message(
        ADMIN_ID,
        f"📦 New Order\n\n"
        f"User : {user_id}\n"
        f"Service : {service}\n"
        f"Quantity : {qty}\n"
        f"Price : ₹{price}\n"
        f"Link : {link}"
    )

    del service_data[user_id]

    await message.answer(
        "✅ Order Placed Successfully!\n\n"
        "Your order has been sent to Admin."
    )
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(e)
        input("Press Enter...")