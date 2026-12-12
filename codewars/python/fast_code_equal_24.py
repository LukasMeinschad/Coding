""" 
Draw 4 cards from playing cars use +, - * / and {} to make the final result equalt to 24

We will code a function equalTo24 that takes 4 parameter a b c d in the range from 1-100

Return a strign such as "2*2*2*3" or "(4+2)*(5-2)". If it is not possible to make 24 write "It's not possible!"


The goal is to solve this recursively

+ Base Case: If we have one number, we just check if its equal to 24 
+ Recursive Step: Make a list of all pairs of numbers from the current set
   + For each pair, try all operations A+B, A-B, B-A, A*B, A/B, B/A
   + Replace the pair (A,B) with the result of the operation
   + This gives us a new set of numbers with one less number
   + Recur with the new set of numbers
"""
from itertools import combinations

def equal_to_24(a,b,c,d):
    def solve(items):
        # Base case: one (value, expression) -> pair left, check for 24
        if len(items) == 1:
            value, expr = items[0]
            return expr[1:-1] if abs(value - 24) < 1e-6 else None # use tolerance for division

        # Recursive step loop through all pairs
        for i, j in combinations(range(len(items)),2):
            (x, ex), (y, ey) = items[i], items[j]
            rest = [item for k, item in enumerate(items) if k not in (i,j)]

            options = [
                (x + y, f"({ex}+{ey})"),
                (x - y, f"({ex}-{ey})"),
                (y - x, f"({ey}-{ex})"),
                (x * y, f"({ex}*{ey})"),
            ]
            if y != 0:
                options.append((x / y, f"({ex}/{ey})"))
            if x != 0:
                options.append((y / x, f"({ey}/{ex})"))

            # Not all the options and the recursion
            for option in options:
                result = solve(rest + [option])
                if result is not None:
                    return result
        return None

    return solve([(n, str(n)) for n in (a,b,c,d)]) or "It's not possible!"

if __name__ == "__main__":
    for nums in [(1, 2, 3, 4), (5, 5, 5, 1), (7, 3, 2, 2), (1, 1, 1, 1)]:
        print(nums, "->", equal_to_24(*nums))