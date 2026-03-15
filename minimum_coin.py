coins = [1,2,5]
t = 11
inf = t+1
dp = [inf]*(t+1)
dp[0]=0

for coin in coins:
    for i in range(coin,t+1):
        dp[i]=min(dp[i],dp[i-coin]+1)

print(dp[t])


