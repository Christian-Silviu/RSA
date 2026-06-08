import random
import math

def generate_number(bits):
    p = random.getrandbits(bits)
    p |= (1 << bits - 1)
    p |= 1
    return p

def generate_prime(bits=512):
    while True:
        candidate = generate_number(bits)
        if miller_rabin(candidate):
            return candidate

def miller_rabin(number):
    sub = number - 1
    highest_power_two = sub & -sub
    q = sub // highest_power_two
    k = highest_power_two.bit_length() - 1
    for i in range(20):
        a = random.randint(2, number - 2)
        temp1 = pow(a, q, number)
        if temp1 == 1:
            continue
        found_neg_one = False
        for _ in range(k):
            temp1 = pow(temp1, 2, number)
            if temp1 == number - 1:
                found_neg_one = True
                break
        if not found_neg_one:
            return False
    return True

def generate_keys(bits=512):
    p = generate_prime(bits)
    q = generate_prime(bits)
    n =  p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    d = pow(e, -1, phi)
    return (n, e), (n, d)

def encrypt(message, public_key):
    n, e = public_key
    m = int.from_bytes(message.encode(), 'big')
    c = pow(m, e, n)
    return c

def decrypt(ciphertext, private_key):
    n, d = private_key
    m = pow(ciphertext, d, n)
    message = m.to_bytes((m.bit_length() + 7) // 8, 'big').decode()
    return message

if __name__ == "__main__":
    public_key, private_key = generate_keys()
    
    message = "This is a top secret message."
    print(f"Original: {message}")
    
    ciphertext = encrypt(message, public_key)
    print(f"Encrypted: {ciphertext}")
    
    decrypted = decrypt(ciphertext, private_key)
    print(f"Decrypted: {decrypted}")
