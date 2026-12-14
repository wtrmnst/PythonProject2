import math


def gcd_bit_count(a, b):
    g = math.gcd(abs(a), abs(b))
    return g.bit_count()

