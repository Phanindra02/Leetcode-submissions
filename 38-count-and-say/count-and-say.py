class Solution:
    def countAndSay(self, n: int) -> str:
        if n==1:
            return '1'
        if n==2: 
            return '11'
        r=self.countAndSay(n-1)
        c=r[0]
        f=1
        s=''
        for i in range(1,len(r)):
            if r[i]==c:
                f+=1
            else:
                s+=str(f)+c
                c=r[i]
                f=1
        s+=str(f)+c
        return s
        