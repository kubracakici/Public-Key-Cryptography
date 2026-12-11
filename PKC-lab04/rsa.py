#functions for this file: generate_keys, encrypt, decrypt
import math_utils


def generate_keys(p, q):
    # Generate RSA keys based on two prime numbers p and q
    n = p * q
    phi = (p - 1) * (q - 1)

    # Choose e such that 1 < e < phi and gcd(e, phi) = 1
    e = 65537  # Common choice for e

    # Calculate d, the modular inverse of e mod phi
    d = math_utils.mod_inverse(e, phi)

    return (e, n), (d, n)  # Public key (e, n), Private key (d, n)

