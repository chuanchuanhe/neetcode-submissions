class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # binary search solution 2
        L = 1
        R = max(piles)
        res = R
        while L <= R:
            k = (L + R) // 2
            totalTime = 0
            for p in piles:
                totalTime += math.ceil(p / k)
            if totalTime <= h:
                res = k
                R = k - 1
            else:
                L = k + 1
        return res