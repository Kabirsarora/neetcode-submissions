from collections import Counter
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        a = Counter(nums[:k])
        right=k-1
        left=0
        ans=[]
        while right<len(nums):
            ans.append(max(a))
            a[nums[left]]-=1
            if a[nums[left]]==0:
                del a[nums[left]]
            left+=1
            right+=1
            if right<len(nums):
                a[nums[right]]+=1
        
        return ans
        #learn how to do it with queue since that is optimal