from telegram import Bot
from scripts.config import TEWI_TELEGRAM_TOKEN, REISEN_TELEGRAM_TOKEN, CHANNEL_ID
from scripts.state import get_turn

def get_bot():
    if get_turn() == "tewi":
        bot = Bot(token=TEWI_TELEGRAM_TOKEN)
        return bot
    else:
        bot = Bot(token=REISEN_TELEGRAM_TOKEN)
        return bot

async def send_message(text: str, reply_to_message_id: int | None = None):
    sent_message = await get_bot().send_message(
        chat_id=CHANNEL_ID,
        text=text,
        reply_to_message_id=reply_to_message_id
    )

    return sent_message