# © Shivam Coder
import requests

from .config import LANGS
from .extract import extract


def fetch_shayari(lang):
    url = LANGS[lang]["url"]
    if not url:
        raise RuntimeError(f"API_{lang.upper()} env me set nahi hai")

    r = requests.get(url, headers={"Accept": "application/json"}, timeout=8)
    r.raise_for_status()
    try:
        data = r.json()
    except ValueError:
        data = r.text  # plain text API

    s = extract(data)
    if not s or not s["text"]:
        raise RuntimeError("API se shayari nahi mili")

    msg = f"{s['text']}\n\n— {s['author']}" if s["author"] else s["text"]
    return msg[:3990] + "…" if len(msg) > 4000 else msg  # Telegram limit 4096
