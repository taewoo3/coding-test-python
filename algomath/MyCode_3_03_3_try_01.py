n, r = map(int, (input().split()))
# r = int(input())
combi = 1
for i in range(n-r+1, n+1):
    combi *= i
    combi //= (i - n + r)
print(combi)