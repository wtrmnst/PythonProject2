from collections import Counter
import heapq


def huffman_codes(text):
    if not text:
        return {}
    counts = Counter(text)
    if len(counts) == 1:
        only_char = next(iter(counts))
        return {only_char: "0"}

    heap = []
    uid = 0
    for ch, freq in counts.items():
        heapq.heappush(heap, (freq, uid, ch))
        uid += 1

    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, uid, (left, right)))
        uid += 1

    codes = {}

    def build(node, prefix):
        if isinstance(node, str):
            codes[node] = prefix
            return
        build(node[0], prefix + "0")
        build(node[1], prefix + "1")

    build(heap[0][2], "")
    return codes
