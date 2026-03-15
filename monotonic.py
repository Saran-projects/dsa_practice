val = [2,1,2,4,3]
stack=[]
ans = [-1]*len(val)

for i in range(len(val)):
    while stack and val[i]<val[stack[-1]]:
        idx = stack.pop()
        ans[idx]=val[i]
    stack.append(i)
print(ans)