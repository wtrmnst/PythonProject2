def modinv(e, phi):
    return pow(e, -1, phi)


def rsa_encrypt(m, e, n):
    return pow(m, e, n)


def rsa_decrypt(c, d, n):
    return pow(c, d, n)

