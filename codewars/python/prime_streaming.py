""" 
Generate an endless generator that yields prime numbers. the generator must be able to produce 
a million primes in a few seconds
"""

class Primes:
    """
    Solution is using the Sieve of Eratosthenes up to a limit
    This effetively crosses out multiples
    1. List ints from 2 -> n
    2. Start with umarked p = 2, keep it and cross out multiples
    3. Move to next unmarked number and repeat
    4. Stop one p^2 > n-every compositve number up to n has at least one prime factor so all unmarked numbers are prine 
    """

    @staticmethod
    def stream():
        yield 2 
        yield 3
        yield 5 
        yield 7
        crossed = {}
        base = Primes.stream() # supplies primes for crossing of
        next(base) # skips two
        p = next(base) # is 3
        square = p * p # 9 first number p has to cross of 

        n = 9 
        while True:
            if n in crossed: # crossed of is composite
                step = crossed.pop(n)
            elif n < square: # never crossed of is prime
                yield n 
                n += 2
                continue 
            else: # n = p*p time to start using p
                step = 2 * p
                p = next(base)
                square = p*p 

            m = n + step # move this prime to its next free od multiple
            while m in crossed:
                m += step 
            crossed[m] = step
            n += 2 