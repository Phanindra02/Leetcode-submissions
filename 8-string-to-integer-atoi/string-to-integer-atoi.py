class Solution:
    def myAtoi(self, s: str) -> int:
        s=s.strip()
        if not s:
            return 0
        sign=1
        i=0
        if s[0]=='-':
            sign=-1
            i=1
        elif s[0]=='+':
            i=1
        res=0
        while i<len(s) and s[i].isdigit():
            res=res*10+int(s[i])
            i+=1
            if res*sign>2**31-1:
                res=2**31-1
                break
            elif res*sign<-2**31:
                res=2**31
                break
        print(res,s)
        return res*sign