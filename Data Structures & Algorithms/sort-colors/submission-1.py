class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # three pointers one pass 
        L = 0
        R = len(nums) - 1
        i = 0

        while i <= R:
            if nums[i] == 0:
                self.swap(nums, i, L)
                L += 1
            if nums[i] == 2:
                self.swap(nums, i, R)
                R -= 1
                i -= 1
            i += 1

    def swap(self, nums: List[int], i: int, j: int) -> None:
        tmp = nums[i]
        nums[i] = nums[j]
        nums[j] = tmp

