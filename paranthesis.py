s = "(([()}))"
stack = []
mp = {')':"(",']':'[','}':'{'}
a = 1
for ch in s:
    if ch in "({[":
        stack.append(ch)
    
    else:
        if not stack or stack.pop()!=mp[ch]:
            a = 0
            break

if a==0:
    print("not valid")
else:
    print("valid")
