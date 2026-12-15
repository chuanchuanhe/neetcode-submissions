class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # brute force # 2
        for i in range(0, len(arr)):
            rightMax = -1
            for j in range(i + 1, len(arr)):
                rightMax = max(arr[j], rightMax)
            arr[i] = rightMax
        return arr