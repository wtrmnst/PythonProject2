def letter_substitution(s):
    chars = list(s)
    changed = True
    while changed:
        changed = False
        chars.sort()
        i = 0
        new_chars = []
        while i < len(chars):
            if i + 1 < len(chars) and chars[i] == chars[i + 1]:
                nxt = "a" if chars[i] == "z" else chr(ord(chars[i]) + 1)
                new_chars.append(nxt)
                i += 2
                changed = True
            else:
                new_chars.append(chars[i])
                i += 1
        chars = new_chars
    return "".join(chars)

