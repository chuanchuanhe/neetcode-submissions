class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        tmp = []
        for element in nums:
            if element == val:
                continue
            else:
                tmp.append(element)
        for i in range(0, len(tmp)):
            nums[i] = tmp[i]
        return len(tmp)