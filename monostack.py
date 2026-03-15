v = [1,23,21,2,3]
stack=[]
ans = [-1]*len(v)

for i in range(len(v)):
    while stack and v[i]<v[stack[-1]]:
        idx = stack.pop()
        ans[idx]=v[i]
    stack.append(i)
print(ans)