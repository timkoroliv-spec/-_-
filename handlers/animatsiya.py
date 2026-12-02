
from aiogram import Router, types, F

rt = Router()


@rt.message(F.photo)
async def rasm(msg: types.Message):
    await msg.answer("Bu rasm 🖼")


@rt.message(F.voice)
async def ovoz(msg: types.Message):
    await msg.answer("Bu ovozli xabar 🎤")


@rt.message(F.video_note)
async def dumaloq_video(msg: types.Message):
    await msg.answer("Bu dumaloq video 🔵")


@rt.message(F.video)
async def video(msg: types.Message):
    await msg.answer("Bu video 🎥")


@rt.message(F.animation)
async def animatsiya(msg: types.Message):
    await msg.answer("Bu GIF animatsiya 🎞")


@rt.message(F.dice)
async def zar(msg: types.Message):
    await msg.answer("Bu tasodifiy o'yin 🎲")


@rt.message(F.location)
async def joylashuv(msg: types.Message):
    await msg.answer("Bu joylashuv 📍")


@rt.message(F.audio)
async def audio(msg: types.Message):
    await msg.answer("Bu audio 🎵")


@rt.message(F.document)
async def fayl(msg: types.Message):
    await msg.answer("Bu fayl 📁")


@rt.message(F.sticker)
async def stiker(msg: types.Message):
    await msg.answer("Bu stiker 😎")


@rt.message(F.text)
async def matn(msg: types.Message):
    await msg.answer("Bu matn 📝")
