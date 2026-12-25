class Solution:
    def firstMissingPositive(self,n:List[int])->int:
        t=max(n)+1
        n=set(n)
        for i in range(1,t+1):
            if i not in n:
                return i
        return 1