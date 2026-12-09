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
                stack.append(el)
            else:
                if stack[-1] in conjugate and el == conjugate[stack[-1]]:
                    stack.pop()        
                else:
                    stack.append(el)
            #print((el, stack))    
        if stack:
            return False
        return True
        