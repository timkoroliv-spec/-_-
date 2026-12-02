
from aiogram import Router, types, F

rt = Router()


@rt.message(F.chat.type.in_(("group", "supergroup")))
async def text(msg: types.Message):

    entities = msg.entities or msg.caption_entities or []

    if any(i.type in ("url", "text_link", "mention") for i in entities):
        await msg.delete()
        await msg.answer("Reklama tarqatmang! 🚫")



