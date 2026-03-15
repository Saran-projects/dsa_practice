t = 4
ar =[2,3,4,5,3,2,4,5,1,1,1,1]
l = 0
r = len(ar)-1
se =[]
ar.sort()
while l<r:
    s = ar[l]+ar[r]
    if s==t:
        se.append((ar[l],ar[r]))
        if ar[l]==ar[r]:
            l+=1
        else:
            l+=1
            r-=1
    elif t>s:
        l+=1
    else:
        r-=1
print(se)