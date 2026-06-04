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