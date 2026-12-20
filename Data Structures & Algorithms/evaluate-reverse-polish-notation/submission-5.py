class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
       
        
        for token in tokens:
            if token != "+" and token != "-" and token != "*" and token != "/":
                stack.append(int(token))
            else:
                num1 = stack.pop()
                num2 = stack.pop()
                # print(num1, num2, token)
                if token == "+":
                    stack.append(num1 + num2)
                elif token == "-":
                    stack.append(num2 - num1)
                elif token == "*":
                    stack.append(num1 * num2)
                else:
                    if num2 == 0:
                        stack.append(0)
                    else:
                        stack.append(int(num2 / num1))
                # print(stack[-1])

        return stack.pop()
                
        