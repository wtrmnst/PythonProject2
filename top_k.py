from collections import Counter


def top_k_frequent(words, k):
    if not words or k <= 0:
        return []
    counts = Counter(words)
    sorted_words = sorted(counts.keys(), key=lambda w: (-counts[w], w))
    return sorted_words[:k]
