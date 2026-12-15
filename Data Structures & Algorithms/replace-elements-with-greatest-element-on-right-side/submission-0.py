class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(0, len(arr)):
            tmp = -math.inf
            for j in range(i + 1, len(arr)):
                arr[i] = max(tmp, arr[j])
                if tmp < arr[j]:
                    tmp = arr[j]
                else:
                    continue
        arr[len(arr) - 1] = -1
        return arr