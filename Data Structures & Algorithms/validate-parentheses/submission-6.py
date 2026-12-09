class Solution:
    def isValid(self, s: str) -> bool:
        conjugate = {
            '(':')',
            '[':']',
            '{':'}',
        }
        stack = []
        for el in s:
            if el not in conjugate:
                if not stack or el != conjugate[stack[-1]]:
                    return False                    
                stack.pop()                   
            else:
                stack.append(el)
        if stack:
            return False
        return True
        