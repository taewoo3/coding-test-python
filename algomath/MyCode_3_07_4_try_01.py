N, S = map(int, input().split())
A = list(map(int, input().split()))

dp = [[0] * (S+1) for i in range(N+1)]

dp[0][0] = 1

for i in range (1, N+1):
    for j in range (0, S + 1):
        r = 0
        if ((j - A[i-1] < 0)):
            r = dp[i-1][j]
        else:
            if (dp[i-1][j] == 1 or dp[i-1][j-A[i-1]] == 1):
                r = 1
        dp[i][j] = r

if (dp[N][S] == 1) :
    print("YES")
else:
    print("NO")