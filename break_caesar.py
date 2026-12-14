def break_caesar(ciphertext):
    best_text = ciphertext
    best_score = -1
    common = set("etaoin")
    for shift in range(26):
        candidate = []
        for ch in ciphertext:
            if "a" <= ch <= "z":
                candidate.append(chr((ord(ch) - ord("a") - shift) % 26 + ord("a")))
            elif "A" <= ch <= "Z":
                candidate.append(chr((ord(ch) - ord("A") - shift) % 26 + ord("A")))
            else:
                candidate.append(ch)
        text = "".join(candidate)
        score = sum(1 for c in text.lower() if c in common)
        if score > best_score:
            best_score = score
            best_text = text
    return best_text

