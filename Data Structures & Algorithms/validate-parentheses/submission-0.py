class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        options = {"(":")","{":"}","[":"]"}
        for c in s:
            if c in options:
                stack.append(c)
            elif c in options.values():
                if stack and options[stack[-1]] == c:
                    stack.pop()
                else:
                    return False
        if not stack:
            return True
        else:
            return False  
            
