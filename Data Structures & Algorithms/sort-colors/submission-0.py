class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # bucket sort; O(N) run time 
        bucket = [0] * 3
        for num in nums:
            bucket[num] += 1
        
        i = 0
        for n in range(0, len(bucket)):
            for j in range(0, bucket[n]):
                nums[i] = n
                i += 1
        
        return nums