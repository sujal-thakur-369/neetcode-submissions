class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9): 
            seen = set() 
            for col in range(9): 
                if board[i][col] == '.': 
                    continue
                if board[i][col] in seen: 
                    return False 
                seen.add(board[i][col]) 
        
        for i in range(9): 
            seen = set() 
            for row in range(9): 
                if board[row][i] == '.': 
                    continue
                if board[row][i] in seen: 
                    return False 
                seen.add(board[row][i]) 

        for i in range(3): 
            for j in range(3): 
                row = i*3 
                col = i*3 
                seen = set() 
                for a in range(row,row+3): 
                    for b in range(col,col+3): 
                        if board[a][b] == '.': 
                            continue 
                        if board[a][b] in seen: 
                            return False 
                        seen.add(board[a][b]) 
        return True


                

                

