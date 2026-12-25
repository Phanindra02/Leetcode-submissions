class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(0, 9):
            r = []
            c = []
            for j in range(0, 9):
                r1 = board[i][j]
                c1 = board[j][i]
                if r1 != ".":
                    if r1 not in r:
                        r.append(r1)
                    else:
                        return False
                if c1 != ".":
                    if c1 not in c:
                        c.append(c1)
                    else:
                        return False
            
        for i in range(0, 3):
            for j in range(0, 3):
                b=[]
                for k in range(0, 3):
                    for l in range(0, 3):
                        b1 = board[i*3+k][j*3+l]
                        if b1 != ".":
                            if b1 not in b:
                                b.append(b1)
                            else:
                                return False
        return True