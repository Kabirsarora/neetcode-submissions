class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        right=0
        left=0
        ans=0
        curr=0
        seen=set()
        while right<=len(s)-1:
            if s[right] not in seen:
                curr+=1
                seen.add(s[right])
                right+=1
            else:
                ans=max(ans,curr)
                if s[left]==s[right]:
                    right+=1
                else:
                    seen.remove(s[left])
                    curr-=1    
                left+=1

        ans=max(ans,curr)
        return ans