class Solution:
    def isValid(self, s: str) -> bool:
        st=[]
        par={')':'(', '}':'{',']':'['}
        for i in s:
            if i in par and st:
                if st[-1]!=par[i]:
                    return False
                st.pop()
                continue
                
            st.append(i)
        if st:
            return False
        return True