class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            current = t
            if t in {'+', '-', '*', '/'}:
                right = stack.pop()
                left = stack.pop()
                if t == "+":
                    current = left + right
                elif t == "-":
                    current = left - right
                elif t == "/":
                    current = left / right
                elif t == "*":
                    current = left * right 
            stack.append(int(current))
        
        return stack.pop()