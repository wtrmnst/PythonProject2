from collections import Counter


def frequency_analysis(text):
    counts = Counter(ch.lower() for ch in text if "a" <= ch.lower() <= "z")
    return sorted(counts.keys(), key=lambda c: (-counts[c], c))

