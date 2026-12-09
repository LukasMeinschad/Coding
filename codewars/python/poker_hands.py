# Make an Algorithm to Rank poker hands

# Main idea is to turn every hand into a score that 
# Python can compare directly
# Each Hand gets transformed into a tuple 
# (category, tiebreakers ...) then score_a > score_b 
# implements the poker rules
from collections import Counter


class PokerHand:

    VALUES = {v: i for i, v in enumerate("23456789TJQKA", start=2)}

    def __init__(self, hand):
        values, suits = self._parse(hand)
        self.score = self._evaluate(values, suits)

    @classmethod 
    def _parse(cls, hand):
        cards = hand.split()
        values = [cls.VALUES[card[0]] for card in cards]
        suits = [card[1] for card in cards]
        return values, suits

    def _evaluate(self, values, suits):
        """ 
        Evaluates the Cards respective to 
        the Texas' Holdem Rules
        """
        # 1. Flush: all five suits the same
        is_flush = len(set(suits)) == 1

        # 2. Straight: five different values in a row, with A-2-3-4-5 as a special case
        vals = sorted(values, reverse=True)
        if vals == [14, 5, 4, 3, 2]:       # the wheel: the ace counts as 1
            vals = [5, 4, 3, 2, 1]
        is_straight = len(set(vals)) == 5 and vals[0] - vals[4] == 4

        # 3. Group by (count, value) so the tiebreak order comes out right
        groups = sorted(Counter(values).items(),
                        key=lambda kv: (kv[1], kv[0]), reverse=True)
        pattern = [count for value, count in groups]   # e.g. [3, 2]
        ranks = [value for value, count in groups]     # e.g. [9, 4]

        # 4. Best category first, return at the first match
        if is_straight and is_flush:
            return (8, vals)          # straight flush (royal flush is the A-high one)
        if pattern == [4, 1]:
            return (7, ranks)         # four of a kind
        if pattern == [3, 2]:
            return (6, ranks)         # full house
        if is_flush:
            return (5, ranks)         # flush
        if is_straight:
            return (4, vals)          # straight
        if pattern == [3, 1, 1]:
            return (3, ranks)         # three of a kind
        if pattern == [2, 2, 1]:
            return (2, ranks)         # two pair
        if pattern == [2, 1, 1, 1]:
            return (1, ranks)         # one pair
        return (0, ranks)             # high card

    def compare_with(self, other):
        """
        Compare the hands
        """
        if self.score > other.score:
            return "Win"
        if self.score < other.score:
            return "Loss"
        return "Tie"

if __name__ == "__main__":
    pk_1 = "KS 2H 5C JD TD"
    pk_2 = "KS JD JD JD TD"
    pk_1_poker = PokerHand(pk_1)
    pk_2_poker = PokerHand(pk_2)
    print(pk_1_poker.score)
    print(pk_2_poker.score)
    print(pk_1_poker.compare_with(pk_2_poker))
