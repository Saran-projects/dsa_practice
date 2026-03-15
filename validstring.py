s = "abcabcer"
seen = set()
l = 0 
maxlen= 0
for i in range(len(s)):
    while s[i] in seen:
        seen.remove(s[l])
        l+=1
    seen.add(s[i])
    maxlen = max(maxlen,i-l+1)

print(maxlen)