class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        num_stack = []

        for token in tokens:
            if token == "+":
                b = int(num_stack.pop())
                a = int(num_stack.pop())
                result = a + b
                num_stack.append(result)
            elif token == "-":
                b = int(num_stack.pop())
                a = int(num_stack.pop())
                result = a - b
                num_stack.append(result)
            elif token == "*":
                b = int(num_stack.pop())
                a = int(num_stack.pop())
                result = a * b
                num_stack.append(result)
            elif token == "/":
                b = int(num_stack.pop())
                a = int(num_stack.pop())
                result = int(a / b)
                num_stack.append(result)
            else:
                num_stack.append(token)
        
        return int(num_stack.pop())
