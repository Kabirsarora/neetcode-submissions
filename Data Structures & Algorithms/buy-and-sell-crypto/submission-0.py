class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans=0
        curr=prices[0]
        nexty=1
        while nexty <=len(prices)-1:
            if prices[nexty]<=curr:
                curr=prices[nexty]
            else:
                ans=max(ans,prices[nexty]-curr)
            
            nexty+=1

        return ans