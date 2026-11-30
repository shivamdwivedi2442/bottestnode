# © Shivam Coder
# Har chat ka apna thread. Ek chat ka Stop dusri chat ko affect nahi karta.
import threading

from .config import INTERVAL, LANGS
from .service import fetch_shayari
from . import telegram_api

_streams = {}  # chat_id -> {"lang": str, "stop": threading.Event}
_lock = threading.Lock()


def _worker(chat_id, lang, stop):
    while not stop.is_set():
        try:
            msg = fetch_shayari(lang)
            if not stop.is_set():  # stop ke baad purani shayari na bhejo
                r = telegram_api.send(chat_id, msg)
                if r.status_code in (400, 403):  # user ne bot block kiya
                    stop_stream(chat_id)
                    return
        except Exception as e:  # noqa: BLE001
            print(f"[{lang}] shayari error: {e}")
        stop.wait(INTERVAL)  # Stop dabte hi turant jaag jata hai


def stop_stream(chat_id):
    with _lock:
        s = _streams.pop(chat_id, None)
    if s:
        s["stop"].set()
        return True
    return False


def start_stream(chat_id, lang):
    """Stream shuru karta hai. Pehle se chal raha tha to True return karta hai (language switch)."""
    was_running = stop_stream(chat_id)
    stop = threading.Event()
    with _lock:
        _streams[chat_id] = {"lang": lang, "stop": stop}
    telegram_api.send(
        chat_id,
        f"{LANGS[lang]['label']} shayari shuru ❤️" if was_running else "I love you ❤️",
    )
    threading.Thread(target=_worker, args=(chat_id, lang, stop), daemon=True).start()
    return was_running
