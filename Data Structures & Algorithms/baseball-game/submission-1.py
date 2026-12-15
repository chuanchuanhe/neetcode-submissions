class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ans = []
        for element in operations:
            if element == "+":
                a = ans.pop()
                b = ans.pop()
                c = a + b
                ans.append(b)
                ans.append(a)
                ans.append(c)
            elif element == "D":
                a = ans.pop()
                ans.append(a)
                ans.append(a * 2)
            elif element == "C":
                ans.pop()
            else:
                ans.append(int(element))

        return sum(ans)