class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # nested for loop to go through row, cols
        # add each row, col, 3x3 grid to a set
            # if the value is in the set, return False
        # Outside the loop return true
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board[r])):
                value = board[r][c]
                if value == ".":
                    continue
                if (value in rows[r] or 
                    value in cols[c] or
                    value in squares[(r // 3, c // 3)]):
                    return False
                rows[r].add(value)
                cols[c].add(value)
                squares[(r // 3, c // 3)].add(value)
        return True