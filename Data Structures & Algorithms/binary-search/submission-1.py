class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # recursive binary search 
        return self.searchBinary(nums, target, 0, len(nums) - 1)

    def searchBinary(self, nums: List[int], target: int, L: int, R: int):
        if L > R:
            return -1
        mid = (L + R) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            return self.searchBinary(nums, target, mid + 1, R)
        if nums[mid] > target:
            return self.searchBinary(nums, target, L, mid - 1)
