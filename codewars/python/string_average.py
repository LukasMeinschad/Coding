"""
We are given a string of numbers between 0-9.
Goal is to find the average of these numbers and 
return it as a floored whole number (no decimal places)
"""
WORDS = ["zero", "one", "two", "three", "four",
         "five", "six", "seven", "eight", "nine"]
WORD_TO_NUM = {word: i for i, word in enumerate(WORDS)}


def average_string(s: str) -> str:
    words = s.split()
    if not words:
        return "n/a"

    try:
        nums = [WORD_TO_NUM[w] for w in words]
    except KeyError:                 # "ten", "eleven", typos, ...
        return "n/a"

    return WORDS[sum(nums) // len(nums)]


if __name__ == "__main__":
    print(average_string("zero nine five two"))      # four
    print(average_string("four six two three"))      # three
    print(average_string("one one eight one"))       # two
    print(average_string(""))                        # n/a
    print(average_string("one ten three"))           # n/a
