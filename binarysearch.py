arr = [1,2,3,4,21,4]
t = 3
arr.sort()
l = 0
r = len(arr)-1

while l<r:
    mid=(l+r)//2
    if t == arr[mid]:
        print("found at",mid+1)
        break
    elif arr[mid]>t:
        r = mid -1
    else:
        l = mid+1


