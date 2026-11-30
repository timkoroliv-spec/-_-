
from aiogram import Router
from aiogram.types import Message

router = Router()


@router.message()
async def guruh(message: Message):

    if message.new_chat_members:
        for user in message.new_chat_members:

            if message.from_user.id == user.id:
                await message.answer(
                    f"{user.first_name}, siz guruhga qo'shildingiz!"
                )
            else:
                await message.answer(
                    f"{user.first_name}, sizni "
                    f"{message.from_user.first_name} guruhga qo'shdi!"
                )

    elif message.left_chat_member:
        user = message.left_chat_member

        if message.from_user.id == user.id:
            await message.answer(
                f"{user.first_name} guruhni tark etdi!"
            )
        else:
            await message.answer(
                f"{user.first_name} guruhdan "
                f"{message.from_user.first_name} tomonidan chiqarildi!"
            )

    elif message.new_chat_title:
        await message.answer(
            f"Guruh nomi {message.from_user.first_name} "
            f"tomonidan {message.new_chat_title} nomiga o'zgartirildi!"
        )

    elif message.new_chat_photo:
        await message.answer(
            f"Guruh rasmi {message.from_user.first_name} "
            f"tomonidan o'zgartirildi!"
        )
