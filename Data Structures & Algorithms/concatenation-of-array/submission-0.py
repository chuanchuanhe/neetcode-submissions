class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [0] * 2 * len(nums)  # creates a new list filled with zeros that is twice as long as nums
        for i in range(0, len(nums)):
            ans[i] = nums[i]
            ans[len(nums) + i] = nums[i]
        return ans