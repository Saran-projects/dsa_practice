arr = list(map(int,input().split()))
t = int(input("enter target element"))
arr.sort()
l = 0
r=len(arr)-1

while l<r:
    m = (l+r)//2
    if arr[m]==t:
        print("target found at:"+m)
    elif t > arr[m]:
        l = m+1
    else:
        high = m-1
        


