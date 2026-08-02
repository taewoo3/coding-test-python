N = int(input())
A = list(map(int, input().split()))

memo = [0] * 99999

for i in range (N):
    memo[A[i] - 1] += 1

result = 0
for i in range (0, 49998):
    result += memo[i]*memo[99998 - i]
result += memo[49999]*(memo[49999]-1)//2
print(result)