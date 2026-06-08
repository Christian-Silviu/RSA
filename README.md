# RSA Encryption with Miller-Rabin Primality Test

An implementation of the RSA encryption method in Python, using the Miller-Rabin 
probabilistic primality test for prime generation.

## How it works

### Miller-Rabin Primality Test
To generate the large primes RSA needs, we use the Miller-Rabin primality test. Given a 
candidate number n, we write n-1 = 2^k * q and test random witnesses against two conditions.
If any witness fails both conditions, the number is definitely composite. If 20 random 
witnesses all pass, the number is considered prime with an error probability of at most 
0.25^20.

### RSA
1. Generate two large primes p and q
2. Compute n = p * q and phi = (p-1) * (q-1)
3. Use public exponent e = 65537
4. Compute private exponent d as the modular inverse of e mod phi
5. Encrypt with c = m^e mod n
6. Decrypt with m = c^d mod n
