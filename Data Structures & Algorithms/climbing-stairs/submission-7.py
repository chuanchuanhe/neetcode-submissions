class Solution:
    def climbStairs(self, n: int) -> int:
        # dynamic programming, bottom up (tabulation), space optimized 
        if n == 1:
            return 1
        if n == 2:
            return 2
        one = 1
        two = 2
        for i in range(3, n + 1):
            i = one + two
            one = two
            two = i
        return two