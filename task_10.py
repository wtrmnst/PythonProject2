def index_of_min(values):
    if not values:
        return -1
    min_idx = 0
    for i in range(1, len(values)):
        if values[i] < values[min_idx]:
            min_idx = i
    return min_idx
