from aiogram import filters, types, Router
rt = Router()
@rt.message(filters.Command("start"))
async def start_hand(msg: types.Message):
    await msg.answer("xush kelibsiz!")


