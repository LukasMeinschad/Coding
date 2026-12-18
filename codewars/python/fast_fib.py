""" 
In this we have to calculate fib(n) with:

fib(0) = 0
fib(1) = 1
fib(n+2) = fib(n+1) fib(n)

An write an algorithm that can handle up to 2_000_000
"""
import time
import math

def fib_recur(n:int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib_recur(n-1) + fib_recur(n-2)



def fib2_recur(n:int, F:list[int]) -> int:
    if F[n] is None:
        if n==0:
            F[n] = 0
        elif n == 1:
            F[n] = 1
        else:
            F[n] = fib2_recur(n-1, F) + fib2_recur(n-2, F)
    return F[n]

def fib2(n:int) -> int:
    """ 
    Fibonacci recursively using dynamic programming with memotization
    """
    return fib2_recur(n, [None] * (n+1))

def is_odd(n:int) -> int:
    return n & 1 

def is_even(n:int) -> int:
    return not is_odd(n)

def fib3(n:int) -> int:
    """
    Uses the closed form formula to compute F_n using the golden ratio

    F_n = [phi^n - psi^n / phi - psi] = [phi^n - psi^n / sqrt(5)]

    With phi = 1 + sqrt(5) / 2 and psi = 1 - sqrt(5) / 2
    """ 
    if n == 0:
        r = 0
    elif n == 1:
        r = 1
    else:
        sqrt_5 = math.sqrt(5)
        phi = float(1 + sqrt_5) / 2
        phi_n = math.pow(phi, n)
        psi_n = float(1) / phi_n
        if is_odd(n):
            psi_n = - psi_n 
        r = round((phi_n - psi_n) / sqrt_5)
        r = int(r)
    return r
        

def mat_mult(A, B):
    return [
        [A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
        [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]],
    ]

def mat_pow(M, n):
    result = [[1, 0], [0, 1]]        # identity matrix
    while n > 0:
        if n % 2 == 1:               
            result = mat_mult(result, M)   
        M = mat_mult(M, M)           
        n //= 2
    return result

def fib(n):
    if n < 0:                        # fib(-n) = (-1)^(n+1) * fib(n)
        r = fib(-n)
        return r if n % 2 else -r
    return mat_pow([[1, 1], [1, 0]], n)[0][1]


t0 = time.perf_counter()
res = fib_recur(30)
t1 = time.perf_counter()
el = t1 - t0
print("Time for the recursive function:",  el)

t0 = time.perf_counter()
res = fib2(30)
t1 = time.perf_counter()
el = t1 - t0
print("Time for the recursive function: (memotization)",  el)

t0 = time.perf_counter()
res = fib3(30)
t1 = time.perf_counter()
el = t1 - t0
print("Time for the function with golden ratio",  el)

t0 = time.perf_counter()
res = fib(30)
t1 = time.perf_counter()
el = t1 - t0 
print("Time for the matrix iteration, ", el)
