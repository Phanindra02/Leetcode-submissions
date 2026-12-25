class Solution:
    def combinationSum2(self,c:List[int],t:int)->List[List[int]]:
        c.sort()
        r=[]
        def btk(f,p,tot):
            if tot==0:
                r.append(p[:])
                return
            if f>len(c)-1 or tot<0:
                return
            for i in range(f,len(c)):
                if i>f and c[i]==c[i-1]:
                    continue
                p.append(c[i])
                btk(i+1,p,tot-c[i])
                p.pop()
        btk(0,[],t)
        return r