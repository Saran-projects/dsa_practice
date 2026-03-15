arr = [2,2,3,453,4,2,6,1]
t = 6
l = 0
window = 0
minlen=float('Inf')
for r in range(len(arr)):
    window+=arr[r]

    while window>=t:
        minlen = min(minlen,r-l+1)
        window-=arr[l]
        l+=1

print(minlen)


