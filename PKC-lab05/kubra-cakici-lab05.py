#Kübra ÇAKICI lab 05 task 2. Paillier cryptosystem.

#(i) Setting. The alphabet will have 27 characters: the blank and the 26 letters of the English alphabet.
#(ii) Generates a public key and a private key. The public key will be randomly generated in the
#required interval.
#(iii) Using the public key, encrypts a given plaintext. There will be a plaintext validation.
#(iv) Using the private key, decrypts a given ciphertext. There will be a ciphertext validation.

import math
import random

# (i) Setting: 27-character alphabet (0 = space, 1-26 = A-Z)
ALPHABET = " ABCDEFGHIJKLMNOPQRSTUVWXYZ"
char_to_int = {ch: i for i, ch in enumerate(ALPHABET)}
int_to_char = {i: ch for i, ch in enumerate(ALPHABET)}


# Miller-Rabin primality test
def is_prime(n, k=40):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False

    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True
#i used miller rabinbecause it is a probabilistic test that can quickly determine if a number is composite or probably prime, 
# making it efficient for generating large prime numbers needed in cryptographic applications like the Paillier cryptosystem.

# Generate a random prime number of given bit length
def generate_prime(bits=16):
    while True:
        p = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(p):
            return p


# Paillier L(x) = (x - 1) / n
def L(x, n):
    return (x - 1) // n


# (ii) Generate public key (n, g) and private key (lambda, mu)
def generate_keys(bits=16):
    while True:
        p = generate_prime(bits)
        q = generate_prime(bits)
        if p != q:
            n = p * q
            phi = (p - 1) * (q - 1)
            if math.gcd(n, phi) == 1:
                break

    n_sq = n * n
    lam = math.lcm(p - 1, q - 1)
    #the reason we use lcm(p-1, q-1) is to ensure that the private key lambda is compatible with the public key n,
    #allowing for correct decryption of ciphertexts in the Paillier cryptosystem.

    # Pick random generator g in Z*_{n^2}
    while True:
        g = random.randrange(2, n_sq)
        if math.gcd(g, n_sq) == 1:
            l_val = L(pow(g, lam, n_sq), n)
            if math.gcd(l_val, n) == 1:
                mu = pow(l_val, -1, n)
                break

    return (n, g), (lam, mu)


# (iii) Plaintext validation and conversion to numbers
def encode_plaintext(text):
    if not isinstance(text, str) or len(text) == 0:
        raise ValueError("Plaintext cannot be empty.")

    text = text.upper()
    blocks = []
    for ch in text:
        if ch not in char_to_int:
            raise ValueError(
                f"Invalid character '{ch}'. Only space and A-Z are allowed."
            )
        blocks.append(char_to_int[ch])
    return blocks


# (iv) Ciphertext validation
def validate_ciphertext(cipher_list, n):
    if not isinstance(cipher_list, list) or len(cipher_list) == 0:
        raise ValueError("Ciphertext must be a non-empty list.")

    n_sq = n * n
    for c in cipher_list:
        if not isinstance(c, int):
            raise ValueError(f"Invalid ciphertext element: {c}")
        if not (0 < c < n_sq):
            raise ValueError(f"Ciphertext {c} is out of range (0, n^2).")
        if math.gcd(c, n_sq) != 1:
            raise ValueError(f"Ciphertext {c} is not coprime with n^2.")


# (iii) Encryption: c = (g^m * r^n) mod n^2
def encrypt(plaintext, public_key):
    n, g = public_key
    n_sq = n * n
    m_blocks = encode_plaintext(plaintext)
    ciphertext = []

    for m in m_blocks:
        if m >= n:
            raise ValueError("Message block must be smaller than n.")

        # Choose random r in Z*_n
        while True:
            r = random.randrange(1, n)
            if math.gcd(r, n) == 1:
                break

        c = (pow(g, m, n_sq) * pow(r, n, n_sq)) % n_sq
        ciphertext.append(c)

    return ciphertext
#because of r^n the encryption is probabilistic, meaning that the same plaintext will yield different ciphertexts each time it is encrypted, 
#enhancing security by preventing attackers from inferring information about the plaintext from repeated ciphertexts.


# (iv) Decryption: m = (L(c^lambda mod n^2) * mu) mod n
def decrypt(ciphertext, public_key, private_key):
    n, _ = public_key
    lam, mu = private_key
    n_sq = n * n

    validate_ciphertext(ciphertext, n)

    chars = []
    for c in ciphertext:
        u = pow(c, lam, n_sq)
        m = (L(u, n) * mu) % n
        if m not in int_to_char:
            raise ValueError(f"Decrypted value {m} is not in the alphabet.")
        chars.append(int_to_char[m])

    return "".join(chars)
#decrypting m -> we first compute u = c^lambda mod n^2, then apply the L function to u to get 
# L(u) = (u - 1) / n. Finally, we multiply L(u) by mu and take the result modulo n to obtain the decrypted value m.


if __name__ == "__main__":
    pub_key, priv_key = generate_keys(bits=16)
    print(f"Public Key (n, g): {pub_key}")
    print(f"Private Key (lambda, mu): {priv_key}\n")

    # Example 1 & 2
    for msg in ["CRYPTOGRAPHY", "KUBRA CAKICI"]:
        enc = encrypt(msg, pub_key)
        dec = decrypt(enc, pub_key, priv_key)
        print(f"Plaintext : {msg}")
        print(f"Encrypted : {enc}")
        print(f"Decrypted : {dec}\n")

    # Validation tests
    try:
        encrypt("KUBRA 123", pub_key)
    except ValueError as e:
        print(f"Plaintext validation error: {e}")

    try:
        decrypt([-5, pub_key[0] ** 2 + 1], pub_key, priv_key)
    except ValueError as e:
        print(f"Ciphertext validation error: {e}")