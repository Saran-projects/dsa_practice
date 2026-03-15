coins = [1,2,5]
t =7
dp = [0]*(t+1)
dp[0]=1
for coin in coins:
    for i in range(coin,t+1):
        dp[i]+=dp[i-coin]

print(dp[t])
