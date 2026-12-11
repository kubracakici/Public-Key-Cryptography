#Kubra CAKICI Lab04
#Task : 1. RSA Encryption and Decryption

#Task Requirements:
#(i) Setting. The alphabet will have 27 characters: the blank and the 26 letters of the English alphabet.
#(ii) Generates a public key and a private key. The public key will be randomly generated in the
#required interval.
#(iii) Using the public key, encrypts a given plaintext. There will be a plaintext validation.
#(iv) Using the private key, decrypts a given ciphertext. There will be a ciphertext validation.

import random
import math

#RSA (Rivest-Shamir-Adleman) is a widely used public-key cryptography algorithm that enables secure data transmission. 
# It relies on the mathematical properties of large prime numbers and modular arithmetic to create a pair of keys: 
# a public key for encryption and a private key for decryption. The security of RSA is based on the difficulty of factoring 
# the product of two large prime numbers, making it computationally infeasible to derive the private key from the public key.


# (i) setting: 27-character alphabet (blank space = 0, a-z = 1-26)
ALPHABET = " ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CHAR_TO_INT = {char: idx for idx, char in enumerate(ALPHABET)}
INT_TO_CHAR = {idx: char for idx, char in enumerate(ALPHABET)}


def is_prime(num):
    # checks if a given number is prime using trial division
    if num < 2:
        return False
    for i in range(2, int(math.isqrt(num)) + 1):
        if num % i == 0:
            return False
    return True


def generate_random_prime(min_val=100, max_val=500):
    # picks a random prime number within the specified range
    while True:
        candidate = random.randint(min_val, max_val)
        if is_prime(candidate):
            return candidate
#the reason we use random prime numbers is to ensure that the keys generated are unique and secure.


def generate_keys():
    # (ii) generates a public key and a private key
    # step 1: choose two distinct random prime numbers p and q
    p = generate_random_prime(100, 300)
    q = generate_random_prime(100, 300)
    while p == q:
        q = generate_random_prime(100, 300)

    # step 2: compute modulus n and euler's totient function phi(n)
    n = p * q
    phi = (p - 1) * (q - 1)

    # step 3: randomly generate public exponent e in interval (1, phi) where gcd(e, phi) == 1
    while True:
        e = random.randint(2, phi - 1)
        if math.gcd(e, phi) == 1:
            break
    #because e must be coprime to phi(n) to ensure that a modular inverse exists for decryption.
    

    # step 4: compute private exponent d as modular multiplicative inverse of e mod phi
    d = pow(e, -1, phi)

    # returns public key (n, e) and private key (n, d)
    return (n, e), (n, d)


def validate_plaintext(plaintext):
    # checks if all characters in the plaintext belong to our 27-character alphabet
    if not plaintext:
        return False, "plaintext cannot be empty."
    for char in plaintext:
        if char not in CHAR_TO_INT:
            return False, f"invalid character found: '{char}'. only space and a-z are allowed."
    return True, "valid"


def validate_ciphertext(ciphertext, n):
    # checks if ciphertext consists of valid integers strictly less than modulus n
    if not ciphertext:
        return False, "ciphertext cannot be empty."
    for block in ciphertext:
        if not isinstance(block, int) or block < 0 or block >= n:
            return False, f"invalid ciphertext block: {block}. must be an integer in [0, {n - 1}]."
    return True, "valid"


def encrypt(plaintext, public_key):
    # (iii) using the public key, encrypts a given plaintext
    n, e = public_key
    plaintext = plaintext.upper()  # normalize input to uppercase to match alphabet

    # validate plaintext before encryption
    is_valid, message = validate_plaintext(plaintext)
    if not is_valid:
        raise ValueError(f"plaintext validation error: {message}")

    # convert each character to its numerical value m and compute c = (m^e) mod n
    ciphertext = []
    for char in plaintext:
        m = CHAR_TO_INT[char]
        c = pow(m, e, n)
        ciphertext.append(c)

    return ciphertext


def decrypt(ciphertext, private_key):
    # (iv) using the private key, decrypts a given ciphertext
    n, d = private_key

    # validate ciphertext before decryption
    is_valid, message = validate_ciphertext(ciphertext, n)
    if not is_valid:
        raise ValueError(f"ciphertext validation error: {message}")

    # compute m = (c^d) mod n for each block and map back to alphabet characters
    decrypted_chars = []
    for c in ciphertext:
        m = pow(c, d, n)
        if m not in INT_TO_CHAR:
            raise ValueError(f"decryption produced out-of-range value: {m}")
        decrypted_chars.append(INT_TO_CHAR[m])

    return "".join(decrypted_chars)


def main():
    # generate public and private keys
    pub_key, priv_key = generate_keys()
    print(f"public key (n, e): {pub_key}")
    print(f"private key (n, d): {priv_key}\n")

    # test 1: single word encryption and decryption
    word_1 = "CRYPTOGRAPHY"
    cipher_1 = encrypt(word_1, pub_key)
    decrypted_1 = decrypt(cipher_1, priv_key)
    assert decrypted_1 == word_1
    print("test 1 (single word):")
    print(f"  original  : '{word_1}'")
    print(f"  encrypted : {cipher_1}")
    print(f"  decrypted : '{decrypted_1}'\n")

    # test 2: phrase with blank space encryption and decryption
    word_2 = "HELLO WORLD"
    cipher_2 = encrypt(word_2, pub_key)
    decrypted_2 = decrypt(cipher_2, priv_key)
    assert decrypted_2 == word_2
    print("test 2 (with space):")
    print(f"  original  : '{word_2}'")
    print(f"  encrypted : {cipher_2}")
    print(f"  decrypted : '{decrypted_2}'")


if __name__ == "__main__":
    main()