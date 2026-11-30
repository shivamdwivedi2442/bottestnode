# © Shivam Coder
# Saari settings env se aati hain. Code me koi link ya key nahi hai.
import os

TOKEN = os.environ.get("BOT_TOKEN")

# Har language ki apni API (env me daalo)
LANGS = {
    "english": {"label": "🇬🇧 English", "url": os.environ.get("API_ENGLISH")},
    "hindi": {"label": "🇮🇳 Hindi", "url": os.environ.get("API_HINDI")},
    "hinglish": {"label": "💬 Hinglish", "url": os.environ.get("API_HINGLISH")},
}

STOP_LABEL = "⏹ Stop"

try:
    INTERVAL = max(3, int(os.environ.get("INTERVAL_SECONDS", "10")))
except ValueError:
    INTERVAL = 10


def assert_config():
    if not TOKEN:
        raise SystemExit("BOT_TOKEN env me nahi mila.")
    missing = [f"API_{k.upper()}" for k, v in LANGS.items() if not v["url"]]
    if missing:
        print("Warning: ye env set nahi hain, un languages ke button kaam nahi karenge:", ", ".join(missing))
