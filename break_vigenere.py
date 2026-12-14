def break_vigenere(ciphertext, key_length):
    common = set("etaoin")
    letters = [ch for ch in ciphertext if ch.isalpha()]
    shifts = []
    for pos in range(key_length):
        col = letters[pos::key_length]
        best_shift = 0
        best_score = -1
        for s in range(26):
            score = 0
            for ch in col:
                base = ord("a") if ch.islower() else ord("A")
                dec = chr((ord(ch) - base - s) % 26 + base).lower()
                if dec in common:
                    score += 1
            if score > best_score:
                best_score = score
                best_shift = s
        shifts.append(best_shift)

    result = []
    k_idx = 0
    for ch in ciphertext:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") - shifts[k_idx % key_length]) % 26 + ord("a")))
            k_idx += 1
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") - shifts[k_idx % key_length]) % 26 + ord("A")))
            k_idx += 1
        else:
            result.append(ch)
    return "".join(result)

