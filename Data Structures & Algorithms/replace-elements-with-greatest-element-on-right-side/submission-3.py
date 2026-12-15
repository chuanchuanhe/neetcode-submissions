class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # suffux max solution
        # initial max = -1
        # reverse iteration
        # new max = max(old max, arr[i])
        rightMax = -1
        for i in range(len(arr)-1, -1, -1):
            tmp = arr[i]
            arr[i] = rightMax
            rightMax = max(rightMax, tmp)
        return arr