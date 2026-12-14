def last_survivor(letters, coords):
    chars = list(letters)
    for idx in coords:
        chars.pop(idx)
    return chars[0]

