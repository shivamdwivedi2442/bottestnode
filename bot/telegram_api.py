# © Shivam Coder
# Telegram se baat karne ka chhota sa layer (sirf `requests`)
import time

import requests

from .config import TOKEN
from .keyboard import KEYBOARD

BASE = f"https://api.telegram.org/bot{TOKEN}"


def tg(method, **params):
    return requests.post(f"{BASE}/{method}", json=params, timeout=35)


def send(chat_id, text):
    return tg("sendMessage", chat_id=chat_id, text=text, reply_markup=KEYBOARD)


def run_polling(on_message):
    offset = None
    while True:
        try:
            params = {"timeout": 25, "allowed_updates": ["message"]}
            if offset is not None:
                params["offset"] = offset
            data = tg("getUpdates", **params).json()
            if not data.get("ok"):
                print("getUpdates error:", data)
                time.sleep(5)
                continue
            for upd in data["result"]:
                offset = upd["update_id"] + 1
                if "message" in upd:
                    try:
                        on_message(upd["message"])
                    except Exception as e:  # noqa: BLE001
                        print("handle error:", e)
        except Exception as e:  # noqa: BLE001
            print("polling error:", e)
            time.sleep(5)
