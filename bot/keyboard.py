# © Shivam Coder
# Message box ke neeche wale buttons
from .config import LANGS, STOP_LABEL

KEYBOARD = {
    "keyboard": [
        [{"text": LANGS["english"]["label"]}, {"text": LANGS["hindi"]["label"]}],
        [{"text": LANGS["hinglish"]["label"]}, {"text": STOP_LABEL}],
    ],
    "resize_keyboard": True,
    "is_persistent": True,
}


def lang_from_label(text):
    """Button ka text -> language key (english / hindi / hinglish)."""
    for key, info in LANGS.items():
        if info["label"] == text:
            return key
    return None
