dict = {')':'(',']':'[','}':'{'}
stack = []
s = '{[{[][][]}]}'
a = 1
for ch in s:
    if ch in '[{(':
        stack.append(ch)
    else:
        
        if not stack or stack.pop()!=dict[ch]:
            a=0
            break
if a ==1:
    print("valid")
else:
    print("not")
