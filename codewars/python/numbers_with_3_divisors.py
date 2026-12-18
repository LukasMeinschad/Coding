from math import isqrt

"""
Goal is to write a function that takes two integers n and m and returns a sorted array of all itegers 
from n to m inclusive which have excatly 3 divisors 
Exactly 5 divisors are numbers with p^4 where p is a prime 

So esentially we just need n <= p^4 <= m all the primes

"""


def solution(n, m):
    limit = isqrt(isqrt(m))            # largest p with p**4 <= m (exact, no float error)

    # Sieve of Eratosthenes up to limit
    is_prime = [True] * (limit + 1)
    is_prime[0:2] = [False, False][:limit + 1]
    for i in range(2, isqrt(limit) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False

    return [p ** 4 for p in range(2, limit + 1) if is_prime[p] and p ** 4 >= n]