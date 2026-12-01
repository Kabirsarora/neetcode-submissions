from collections import Counter
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        right=1
        left=0
        ans=1
        a=Counter(s[left:right+1])
        while right<len(s):
            if (right-left+1) - max(a.values()) <= k:
                ans=max(ans,right-left+1)
                right+=1
                if right<len(s):
                    a[s[right]]+=1
            else:
                a[s[left]]-=1
                left+=1
        
        return ans

                
            