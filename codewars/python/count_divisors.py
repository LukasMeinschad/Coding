""" 
Goal is to finding a sum S(n) of all divisors for a given integer n.
This function should run for large values n without a timeout error.
Bruteforce will therefore not work

What can we use:

+ For any natural k the number S(k) is the same as the number of 
  pairs (a, b) such that a * b <= k
+ This allows us to partition all the solutions into classes


We solve this the following in O(sqrt(n)) time complexity:

+ We look only up to the square root of n
+ For each integer we check if it n % i == 0, then i is a divisor
+ next we check if n // i is a divisor and add it to the sum
"""
import math
def count_divisors(n):
    if n <= 0:
        raise ValueError("Input must be a positive integer")
    total_divisors = 0

    # outer loop goes through all the numbers from 1 up to n
    for num in range(1, n + 1):
        sqrt_num = math.isqrt(num)  # integer square root of num
        for i in range(1, sqrt_num + 1):
            if num % i == 0:
                total_divisors += 1  # i is a divisor
                if i != num // i:
                    total_divisors += 1  # num // i is also a divisor
    return total_divisors

""" 
The solution that doesnt time out uses the Dirichlet hyperbol method

Instead of looking through all numbers and checking which divisors go in

We now pick a divisor i and ask how many numbers 1 - n are divisible by i

By counting:

    + multiples of i are 1i, 2i, 3i, ..., ki where k = n // i
    + The number of multiples of i is exactly k = n // i
    + Further every divisor pair (a,b) mutiplies to a number <= n

Formulated in a algorithm:

    1. Loop from i=1 to sqrt(n) count all pairs where first number a is <= sqrt(n)
    2. multiply by 2 because of symmetry (a,b) and (b,a)
    3. Substract the overlap - sqrt_n * sqrt_n because we counted pairs like (sqrt_n, sqrt_n) twice
"""
def count_divisors(n):
    if n <= 0:
        raise ValueError("Input must be a positive integer")
    sqrt_n = math.isqrt(n)
    total = 0
    for i in range(1, sqrt_n + 1):
        total += n // i  # count multiples of i

    return 2 * total - sqrt_n * sqrt_n  # account for symmetry and overlap

     

print(count_divisors(5))
