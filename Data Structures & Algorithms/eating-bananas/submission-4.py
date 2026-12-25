class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # binary search; len(piles) <= h; lower bound is 1, upper bound is max of piles; look for the first k that satisfy totalTime <= h 
        L = 1
        R = max(piles)
        while L <= R:
            k = (L + R) // 2
            totalTime = 0
            for p in piles:
                totalTime += math.ceil(p / k)
            if totalTime <= h:
                R = k - 1
            else:
                L = k + 1
        return L

        