arr = [2,3,4,2,245,35,563,7,53]
k = 4
window_sum = sum(arr[:k])
max1 = window_sum
marr = 0
for i in range(k,len(arr)):
    window_sum = window_sum - arr[i-k]+arr[k]
    if max1<window_sum:
        max1 = window_sum
        marr = i-k+1

print(arr[marr:marr+k])
print(max1)