# © Shivam Coder
# Kisi bhi API ke response se shayari ka text + author nikalta hai.
import random

TEXT_KEYS = ["content", "shayari", "shayri", "quote", "text", "message", "body", "sher", "poem"]
AUTHOR_KEYS = ["author", "writer", "poet", "by"]


def _pick(d, keys):
    for k in keys:
        v = d.get(k)
        if isinstance(v, str) and v.strip():
            return v.strip()
    return None


def extract(data):
    if isinstance(data, str):
        t = data.strip()
        return {"text": t, "author": None} if t else None

    if isinstance(data, list):
        return extract(random.choice(data)) if data else None

    if isinstance(data, dict):
        # PoetryDB style: { title, author, lines: [...] } -> poem me se 2-4 lines
        if isinstance(data.get("lines"), list):
            lines = [str(x).strip() for x in data["lines"] if str(x).strip()]
            if not lines:
                return None
            n = min(len(lines), random.randint(2, 4))
            start = random.randint(0, len(lines) - n)
            return {"text": "\n".join(lines[start:start + n]), "author": _pick(data, AUTHOR_KEYS)}

        text = _pick(data, TEXT_KEYS)
        if text:
            return {"text": text, "author": _pick(data, AUTHOR_KEYS)}

        # nested: { data: ... } / { result: [...] }
        for k in ("data", "result", "results", "quote", "shayari"):
            if k in data and not isinstance(data[k], str):
                inner = extract(data[k])
                if inner:
                    return inner

        # aakhri koshish: pehli lambi string value
        for v in data.values():
            if isinstance(v, str) and len(v.strip()) > 10:
                return {"text": v.strip(), "author": None}
    return None
