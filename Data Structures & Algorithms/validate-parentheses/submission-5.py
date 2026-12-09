class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False
        conjugate = {
            '(':')',
            '[':']',
            '{':'}',
        }
        stack = []
        for el in s:
            if not stack:
                if el not in conjugate:
                    return False
                stack.append(el)
            else:
                if el not in conjugate and el != conjugate[stack[-1]]:
                    return False
                if el == conjugate[stack[-1]]:
                    stack.pop()        
                else:
                    stack.append(el)
        if stack:
            return False
        return True
        