# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # binary search 
        L = 1 
        R = n

        while L <= R:
            mid = (L + R) // 2
            if isBadVersion(mid) is True:
                R = mid - 1
            if isBadVersion(mid) is False:
                L = mid + 1 
        
        # L points to first bad version
        return L 