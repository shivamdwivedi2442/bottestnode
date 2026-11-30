# © Shivam Coder
from bot.config import assert_config
from bot.telegram_api import run_polling
from bot.handlers import handle_message

if __name__ == "__main__":
    assert_config()
    print("Shayari bot chal raha hai (English / Hindi / Hinglish)...")
    run_polling(handle_message)
