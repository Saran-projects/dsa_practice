arr = list(map(int,input().split()))
t = int(input())
seen = {0:1}
sum = 0
count = 0

for i in arr:
    sum+=i

    if sum - t in seen:
        count+=seen[sum-t]
    
    seen[sum] = seen.get(sum,0)+1
print(count)
