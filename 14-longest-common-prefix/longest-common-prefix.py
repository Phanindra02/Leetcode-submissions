class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res=''
        i=0
        while True:
            if i>=len(strs[0]):
                return res
            temp=strs[0][i]
            for j in strs[1:]:
                if i>=len(j) or j[i]!=temp:
                    return res
            res+=temp
            i+=1