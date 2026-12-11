class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ("+", "-", "*", "/")
        for tok in tokens:
            if tok not in operators:
                stack.append(int(tok))
            else:
                operand2 = stack.pop()
                operand1 = stack.pop()
                result = self.calc(tok, operand1, operand2)
                stack.append(result)
        
        return stack[-1]
    
    def calc(self, op, a, b):
        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        elif op == "/":
            q = abs(a) // abs(b)
            return -q if (a < 0) != (b < 0) else q