class Solution:
    def fourSum(self, n: List[int], t: int) -> List[List[int]]:
        if(len(n) < 4): 
            return []
        n.sort()
        r=set()
        for i in range(len(n)):
            s=n[i]
            t1=t-s
            for j in range(i+1,len(n)):
                u=n[j]
                t2=t1-u
                l,h=j+1,len(n)-1
                while l<h:
                    if n[l]+n[h]==t2:
                        r.add((s,u,n[l],n[h]))
                        l+=1
                        h-=1
                    elif n[l]+n[h]>t2:
                        h-=1
                    else:
                        l+=1
        return list(i for i in r)