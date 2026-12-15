class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = 0
        cnt = 0
        for i in range(0, len(nums)):
            if (nums[i] == 1):
                cnt += 1
                res = max(res, cnt)
            else:
                cnt = 0
        return res