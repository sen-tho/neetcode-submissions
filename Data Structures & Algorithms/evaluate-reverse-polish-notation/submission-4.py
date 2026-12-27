
# initialize set of operator symbols
# initialize stack (list):
# traverse tokens list
    # if element not in set of operator symbols (its a number):
        # convert to int by casting to int and append to stack
    # if element in set of operator symbols 
        # for (-) negative symbol:
            # check if stack not empty and store popped value as product of (-1)
            # pop last value from stack again to get 2nd value, add to stored value above and append this to stack
        # ensuring negative values preserve negative 
    

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {"-", "+", "/", "*"}

        for t in tokens:
            if t == "-":
                temp = stack.pop() * -1
                stack[-1] += temp
            elif t == "+":
                temp = stack.pop()
                stack[-1] += temp
            elif t == "*":
                toMult = stack.pop()
                stack[-1] *= toMult
            elif t == "/":
                toDivide = stack.pop()
                stack[-1] = int(stack[-1] / toDivide)
            else:
                num = int(t)
                stack.append(num)
        return stack[0]
            
