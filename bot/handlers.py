# © Shivam Coder
from .config import LANGS, STOP_LABEL
from .keyboard import lang_from_label
from .streams import start_stream, stop_stream
from .telegram_api import send


def handle_message(msg):
    chat_id = msg["chat"]["id"]
    text = (msg.get("text") or "").strip()
    command = text.split("@")[0]

    if command == "/start":
        send(chat_id, "Kaunsi shayari chahiye? Neeche se chuno 👇")
        return

    if text == STOP_LABEL or command == "/stop":
        was = stop_stream(chat_id)
        send(
            chat_id,
            "Band kar diya. Phir se shuru karne ke liye koi language dabao 👇"
            if was
            else "Abhi kuch chal nahi raha. Language dabao 👇",
        )
        return

    lang = lang_from_label(text)
    if lang:
        if not LANGS[lang]["url"]:
            send(chat_id, f"{LANGS[lang]['label']} ki API abhi set nahi hai (env me API_{lang.upper()} daalo).")
        else:
            start_stream(chat_id, lang)
