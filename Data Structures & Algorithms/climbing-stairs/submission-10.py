class Solution:
    def climbStairs(self, n: int) -> int:
        # dynamic programming, top down (memoization)
        memo = [0] * (n + 1)
        return self.climb(memo, n)
    
    def climb(self, memo: List, n: int) -> int: 
        if n == 1:
            memo[1] = 1
            return 1
        if n == 2:
            memo[2] == 2
            return 2
        if memo[n] != 0:
            return memo[n]
        
        memo[n] = self.climb(memo, n - 1) + self.climb(memo, n - 2)
        return memo[n]

        