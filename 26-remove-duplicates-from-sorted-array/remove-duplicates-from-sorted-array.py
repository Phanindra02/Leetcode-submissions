class Solution:
    def removeDuplicates(self, n: List[int]) -> int:
        d=sorted(list(set(n)))
        for i in range(len(d)):
            n[i]=d[i]
        return len(d)