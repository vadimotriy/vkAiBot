import requests

from vkbottle.bot import Message
from PIL import Image

from bot.log import logger
from bot.ai_api import get_text_request

def main(bot):
    # Начать
    @bot.on.private_message(text="Начать")
    async def start_answer(message: Message):
        text = f"Бот AI запущен"
        logger.info(f"Start, id={message.from_id}")

        await message.answer(text)
    
    @bot.on.private_message(text="<msg>")
    async def answer_text(message: Message, msg):
        text = f"Запрос принят. Запрос отправлен в Nemotron"
        information = await message.answer(text)
        logger.info(f"Text request, id={message.from_id}")

        try:
            answer = get_text_request(message.text)
            await bot.api.messages.delete(
                cmids=[information.conversation_message_id],
                delete_for_all=1,
                peer_id=message.peer_id
            )
            await message.answer(answer)

        except Exception as e:
            await bot.api.messages.delete(
                cmids=[information.conversation_message_id],
                delete_for_all=1,
                peer_id=message.peer_id
            )
            await message.answer("Nemotron дал сбой, не смог обработать запрос")
            print(e)