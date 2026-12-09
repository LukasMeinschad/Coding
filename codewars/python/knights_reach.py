""" 
Goal is to compute how much distinct tiles a knight can visit 
in a 8x8 chess board with exactly n moves

Ruleset:

+ x y are the knights starting coordinates
+ n is the exact number of moves the knight must make
+ the night moves in a l shape and cannot leave the board 
+ the knight may revisit squares along the way but each possible final square should be counted only once
"""
MOVES = [(1, 2), (2, 1), (2, -1), (1, -2),
         (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def many_horse(x: int, y: int, n: int) -> int: 
    def is_in_board(cx: int, cy: int) -> bool:
        return 1 <= cx <= 8 and 1 <= cy <= 8 

    def knight_moves(cx: int, cy: int) -> list:
        """
        All squares a knight can legally jump from (cx, cy)
        """
        return [(cx + dx, cy + dy) for dx,dy in MOVES 
                if is_in_board(cx + dx, cy + dy)]

    current = {(x,y)}
    for _ in range(n):
        current = {pos for cx, cy in current for pos in knight_moves(cx,cy)}
    return len(current)



if __name__ == "__main__":
    print(many_horse(4,4,1))

