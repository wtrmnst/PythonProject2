def guests_by_seat(seats):
    n = len(seats)
    result = [0] * n
    for guest_idx, seat_num in enumerate(seats):
        result[seat_num - 1] = guest_idx + 1
    return result
