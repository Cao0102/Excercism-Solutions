def find_fewest_coins(coins, target):
    if target < 0:
        raise ValueError("target can't be negative")
    dp = [10000000]*(target+1)
    dp[0] = 0
    last = [-1]*(target+1)
    for i, v in enumerate(dp):
        for c in coins:
            if i-c >= 0 and dp[i-c]+1 <= dp[i]:
                dp[i] = dp[i-c]+1
                last[i] = i-c
    if dp[target] == 10000000:
        raise ValueError("can't make target with given coins")
    i = target
    ans = []
    while i > 0:
        ans.append(i-last[i])
        i = last[i]
    return sorted(ans)
