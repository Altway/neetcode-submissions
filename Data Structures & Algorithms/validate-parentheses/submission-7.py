class Solution:
    def isValid(self, s: str) -> bool:
        conjugate = {
            '(':')',
            '[':']',
            '{':'}',
        }
        stack = []
        for el in s:
            if el in conjugate:
                stack.append(el)
            elif not stack or el != conjugate[stack[-1]]:
                return False                                       
            else:
                stack.pop() 

        return not stack
        