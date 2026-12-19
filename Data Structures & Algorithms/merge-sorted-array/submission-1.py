class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # three pointers with extra space 
        copy1 = nums1[0:m]
        k = 0
        i = 0
        j = 0
        while i < m and j < n:
            if copy1[i] <= nums2[j]:
                nums1[k] = copy1[i]
                k += 1
                i += 1
            else:
                nums1[k] = nums2[j]
                k += 1
                j += 1
        while i < len(copy1):
            nums1[k] = copy1[i]
            k += 1
            i += 1
        while j < len(nums2):
            nums1[k] = nums2[j]
            k += 1
            j += 1

