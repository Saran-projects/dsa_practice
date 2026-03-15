from collections import defaultdict
nums = [0,4,2,2]
target = 2
count = 0
prefix = 0
m = defaultdict(int)
res =[]

for i in range(len(nums)):
    prefix+=nums[i]

    if prefix-target in m:
        count+=m[prefix-target]
        res.append([prefix,i])
    
    m[prefix]+=1

print(count)
print(res)

