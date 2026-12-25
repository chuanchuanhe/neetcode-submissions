class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # practice merge sort 
        L = 0
        R = len(nums) -1
        self.mergeSort(nums, L, R)
        
    def mergeSort(self, nums: List[int], L: int, R: int) -> None:
        if L >= R:
            return 
        mid = (L + R) // 2
        self.mergeSort(nums, L, mid)
        self.mergeSort(nums, mid + 1, R)
        self.merge(nums, L, R, mid)

    def merge(self, nums: List[int], L: int, R: int, m: int) -> None:
        left = nums[L : m + 1]
        right = nums[m + 1 : R + 1]
        i = 0
        j = 0 
        k = L
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                nums[k] = left[i]
                k += 1
                i += 1
            else:
                nums[k] = right[j]
                k += 1 
                j += 1
        while i < len(left):
            nums[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            nums[k] = right[j]
            j += 1
            k += 1
