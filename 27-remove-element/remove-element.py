class Solution:
    def removeElement(self, n: List[int], v: int) -> int:
        d=[]
        for i in n:
            if i!=v:
                d.append(i)
        for i in range(len(d)):
            n[i]=d[i]
        return len(d)