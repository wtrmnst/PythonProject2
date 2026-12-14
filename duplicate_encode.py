from collections import Counter


def duplicate_encode(text):
    lower_text = text.lower()
    counts = Counter(lower_text)
    return "".join("(" if counts[ch] == 1 else ")" for ch in lower_text)
