class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool: 
        for i in range(9):
            ro = set()
            for j in range(9):
                if board[i][j]==".":
                    continue
                elif board[i][j] in ro:
                    return False
                ro.add(board[i][j])    
        for i in range(9):
            co = set()
            for j in range(9):
                if board[j][i]==".":
                    continue
                elif board[j][i] in co:
                    return False
                co.add(board[j][i])        
        
        for i in range(0,9,3):
            for j in range(0,9,3):
                s = set()
                for r in range(i,i+3):
                    for c in range(j,j+3):
                        if board[r][c]==".":
                            continue
                        elif board[r][c] in s:
                            return False
                        s.add(board[r][c])        


        return True
        