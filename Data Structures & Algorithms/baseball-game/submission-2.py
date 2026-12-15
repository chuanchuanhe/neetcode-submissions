class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack, res = [], 0
        for element in operations:
            if element == "+":
                res += stack[-1] + stack[-2]
                stack.append(stack[-1] + stack[-2])
            elif element == "C":
                res -= stack.pop()
            elif element == "D":
                res += 2 * stack[-1]
                stack.append(2 * stack[-1])
            else:
                res += int(element)
                stack.append(int(element))
        return res