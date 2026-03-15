ar = list(map(int,input().split()))
t = int(input("enter target sum"))
l = 0
windowsum=0
minlen=float('inf')
for r in range(len(ar)):
    windowsum += ar[r]
    if windowsum>=t:
        minlen=min(minlen,r-l+1)
        l+=1
print(minlen)
