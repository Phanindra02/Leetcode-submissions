class Solution:
    def combinationSum(self, c: List[int], t: int) -> List[List[int]]:
        def btk(c,r,p=[],i=0,tot=0):
            if tot==t:
                r.append(p[:])
                return
            for i in range(i,len(c)):
                if tot+c[i]>t:
                    return
                p.append(c[i])
                btk(c,r,p,i,tot+c[i])
                p.pop()
        c.sort()
        r=[]
        btk(c,r)
        return r