class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = 0
        cnt = 0
        for i in range(0, len(nums)):
            if nums[i] == 0:
                res = max(res, cnt)
                cnt = 0
            else: 
                cnt += 1
        return max(cnt, res)