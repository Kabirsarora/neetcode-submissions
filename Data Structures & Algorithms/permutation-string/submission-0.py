from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        right=len(s1)-1
        a=Counter(s1)
        b=Counter(s2[:right+1])
        left=0
        if right>len(s2):
            return False
        
        while right<len(s2):
            if a==b:
                return True
            else:
                b[s2[left]]-=1
                if b[s2[left]]==0:
                    del b[s2[left]]
                left+=1
                right+=1
                if right<len(s2):
                    b[s2[right]]+=1
        
        return False

                

