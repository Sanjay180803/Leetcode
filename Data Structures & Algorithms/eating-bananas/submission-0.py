class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)

        while l < r:
            rate = (l + r) // 2

            hours = 0
            for pile in piles:
                hours += (pile + rate - 1) // rate # equivalen to if (pile%rate!=0): hours+=1

            if hours <= h:
                r = rate      
            else:
                l = rate + 1   

        return r