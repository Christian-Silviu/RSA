import random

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
    