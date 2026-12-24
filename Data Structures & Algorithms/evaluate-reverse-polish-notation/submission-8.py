class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        num_stack = []

        for token in tokens:
            if token == "+" or token == "-" or token == "*" or token == "/":
                a = int(num_stack.pop())
                b = int(num_stack.pop())

                if token == "+": result = b + a
                elif token == "-": result = b - a
                elif token == "*": result = b * a
                else: result = b / a

                num_stack.append(result)

            else:
                num_stack.append(int(token))

        
        return int(num_stack.pop())
