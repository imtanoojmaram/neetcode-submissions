class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # Redundant of repeated work : checking rows, columns, and 3×3 boxes separately where we go through each element 3 times 
        # Instead of checking rows, columns, and 3×3 boxes separately, we can validate the entire Sudoku board in one single pass, because at each index we have a value for row, col, box all three
        
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[r//3, c//3]:
                    return False
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                squares[r // 3, c // 3].add(board[r][c])

        return True 

        # Learnings
        # 1. Nested hashmap with hashset. we used this in group anagrams, lists inside hashmap. This is literally the same blueprint, where we group the numbers and store them. to ensure duplicates we are using sets.

