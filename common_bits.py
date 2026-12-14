def has_common_bits(a, b):
    return (a & b).bit_count() >= 2

