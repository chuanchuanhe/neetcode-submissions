# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        # binary search recursive: space complexity is O(logN), which is worse then iterative O(1)
        L = 1
        R = n
        mid = (L + R) // 2 
        return self.guessRecursive(L, R, mid)
    
    def guessRecursive(self, L: int, R: int, mid: int) -> int:
        if guess(mid) == 0: 
            return mid 
        if guess(mid) == 1:
            L = mid + 1 
            mid = (L + R) // 2 
            return self.guessRecursive(L, R, mid)
        if guess(mid) == -1: 
            R = mid - 1
            mid = (L + R) // 2 
            return self.guessRecursive(L, R, mid)