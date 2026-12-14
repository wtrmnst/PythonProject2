def encode(text, codes):
    return "".join(codes[ch] for ch in text)


def decode(bits, codes):
    reverse = {code: ch for ch, code in codes.items()}
    result = []
    acc = ""
    for b in bits:
        acc += b
        if acc in reverse:
            result.append(reverse[acc])
            acc = ""
    return "".join(result)
