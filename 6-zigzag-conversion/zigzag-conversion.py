class Solution:
    def convert(self,s:str,row:int)->str:
        if row==1:
            return s
        res=["" for _ in range(row)]
        i,j=0,0
        down=-1
        while i<len(s):
            if i%(row-1)==0:
                down *= -1
            res[j] += (s[i])
            i += 1
            j += down
        return "".join(res)