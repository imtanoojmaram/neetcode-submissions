class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # 9 rows/lists : i ; 9 indices of each list/row : j

        for row in board:
            seen = set()
            for s in row:
                if s == '.':
                    continue
                if s in seen:
                    return False
                seen.add(s)
            
            # handling cols
        for i in range(0, 9):
            nums = set()
            for j in range(0, 9):
                if board[j][i] != '.' and int(board[j][i]) not in nums:
                    nums.add(int(board[j][i]))
                elif board[j][i] == '.':
                    pass
                else:
                    return False
            
        # handling boxes
        for square in range(9):
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = (square // 3) * 3 + i
                    col = (square % 3) * 3 + j
                    if board[row][col] == ".":
                        continue
                    if board[row][col] in seen:
                        return False
                    seen.add(board[row][col])
        
        return True

        # learnings
        # 1. In brute force, the key is mathematical manipulation of numbers. logic is very simple when you understand the structure when dealing with boxes
        # the structure is you assign a number for each box. then inside when you traverse through the box, you use that box number and manipulate the row's&column's traversing numbers inside that box
        # In 1st box, outer index is 0. inside the box the indicies used are 0,1,2 to traverse. 
        # For 2nd box, outer index is 1. inside the box, the indices for row should stay same 0,1,2 but the column indicies should become 3, 4, 5.
        # similarly, when you go to 4th box, row indicies should become 3, 4, 5 and column indicies should start from 0,1,2. and so on
        # this manipulation of numbers is possible with tweo mathematical operations division and modulus
        # division(//) - quotient (rounded) ; modulo(%) - reminder
        # we use each of these tools behavior to achiever our pattern of number required to solve problem or traverse through in structure of boxes

        # 2. Using hashset
        #  

            


