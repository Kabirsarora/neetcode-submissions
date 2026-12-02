class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]

        for tok in tokens:
            if tok=="+":
                stack.append(int(stack.pop()) + int(stack.pop()))
            elif tok=="-":
                a=stack.pop()
                b=stack.pop()
                stack.append(b-a)
            elif tok=="*":
                stack.append(int(stack.pop()) * int(stack.pop()))
            elif tok=="/":
                a=int(stack.pop())
                b=int(stack.pop())
                stack.append(int(b/a))
            else:
                stack.append(int(tok))

        return stack[-1]
        
        
    