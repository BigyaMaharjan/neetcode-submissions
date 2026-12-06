class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        
        for c in tokens:
            if c == "+":
                stack.append(stack.pop() + stack.pop())
            elif c == "-": 
                a, b = stack.pop(), stack.pop() # for divisioN aNd substract we Need the order of popped items 
                stack.append(b - a)
            elif c == "*":
                stack.append(stack.pop() * stack.pop())
            elif c == "/":
                a, b = stack.pop(), stack.pop()
                stack.append(int(b / a)) # we do iNt because the default is decimal divisioN
            else:
                stack.append(int(c)) # because the response required is inth
        
        return stack[0]