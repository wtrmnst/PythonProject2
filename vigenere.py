def vigenere_encrypt(text, key):
    result = []
    k_idx = 0
    klen = len(key)
    for ch in text:
        if "a" <= ch <= "z":
            shift = ord(key[k_idx % klen].lower()) - ord("a")
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
            k_idx += 1
        elif "A" <= ch <= "Z":
            shift = ord(key[k_idx % klen].lower()) - ord("a")
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
            k_idx += 1
        else:
            result.append(ch)
    return "".join(result)


def vigenere_decrypt(text, key):
    result = []
    k_idx = 0
    klen = len(key)
    for ch in text:
        if "a" <= ch <= "z":
            shift = ord(key[k_idx % klen].lower()) - ord("a")
            result.append(chr((ord(ch) - ord("a") - shift) % 26 + ord("a")))
            k_idx += 1
        elif "A" <= ch <= "Z":
            shift = ord(key[k_idx % klen].lower()) - ord("a")
            result.append(chr((ord(ch) - ord("A") - shift) % 26 + ord("A")))
            k_idx += 1
        else:
            result.append(ch)
    return "".join(result)

