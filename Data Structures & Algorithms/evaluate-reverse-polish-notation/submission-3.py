class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        numStack = [] 

        for t in tokens:
            if t not in ["+", "-", "*", "/"]:
                numStack.append(int(t))
            else:
                n1 = numStack.pop()
                n2 = numStack.pop() 

                if t == "+": 
                    numStack.append(n1 + n2)
                elif t == "-":
                    numStack.append(n2 - n1)
                elif t == "*": 
                    numStack.append(n1 * n2)
                elif t == "/":
                    numStack.append(int(n2 / n1))
        
        return numStack[0]



        