arr = list(map(int,input().split()))
k = int(input("enter size of sliding window"))
if k>len(arr):
    print("not possible")
    exit
windowsum = sum(arr[:k])
max1 = windowsum
marr=0
for i in range(k,len(arr)):
    windowsum = windowsum - arr[i-k]+arr[i]
    if windowsum > max1:
        max1 = windowsum
        marr=i-k+1

maxwin=arr[marr:marr+k]
print(maxwin)
print(max1)
