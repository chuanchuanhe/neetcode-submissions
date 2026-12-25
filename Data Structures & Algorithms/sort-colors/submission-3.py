class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # practice quick sort 
        L = 0
        R = len(nums) - 1
        self.quickSort(nums, L, R)

    def quickSort(self, nums: List[int], L: int, R: int) -> None:
        if L >= R:
            return 
        pivot = nums[R]
        pointer = L 
        for i in range(L, R):
            if nums[i] <= pivot:
                tmp = nums[pointer]
                nums[pointer] = nums[i]
                nums[i] = tmp 
                pointer += 1
        nums[R] = nums[pointer]
        nums[pointer] = pivot

        self.quickSort(nums, L, pointer - 1)
        self.quickSort(nums, pointer + 1, R)

