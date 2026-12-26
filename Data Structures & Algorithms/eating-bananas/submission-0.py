class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxi=0
        for i in range(len(piles)):
            if piles[i]>maxi:
                maxi=piles[i]

        left=1
        right=maxi
        ans=1000000000000000000000
        while left<right:
            k=(left+right)//2
            hours=0
            for i in range(len(piles)):
                hours+=math.ceil(piles[i]/k)

            if hours>h:
                left=k+1
            else:
                right=k
        return left
