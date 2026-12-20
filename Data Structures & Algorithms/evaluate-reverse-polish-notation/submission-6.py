class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def eval_helper() -> int:
            num1 = int(stack[-3])
            num2 = int(stack[-2])
            op = stack[-1]
            result = 0
            if op == "+":
                result = num1 + num2
            elif op == "-":
                result = num1 - num2
            elif op == "*":
                result = num1 * num2
            elif op == "/":
                result = int(num1 / num2)
            return result

        stack = []
        for token in tokens:
            stack.append(token)
            if token in "+-*/":
                result = eval_helper()
                stack.pop()
                stack.pop()
                stack.pop()
                stack.append(str(result))
        return int(stack[0])