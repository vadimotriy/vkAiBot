import datetime
import os

from dotenv import load_dotenv
from vkbottle.bot import Bot

from bot.handlers import main


load_dotenv(".env")
vk_api = os.getenv("VK_API")


bot = Bot(vk_api)
bot.labeler.vbml_ignore_case = True

if __name__ == "__main__":
    main(bot)
    print(f'start at {datetime.datetime.now()}')
    bot.run_forever()