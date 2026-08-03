N = int(input())
A = list(map(int, input().split()))
sum = 0
for i in range(0, N):
    sum += A[i]
    sum %= 100
print(sum % 100)