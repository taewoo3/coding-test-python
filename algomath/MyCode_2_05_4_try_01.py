import math
def isPrime(N):
    limit = int(math.sqrt(N))
    for i in range(2, limit + 1):
        if (N % i == 0):
            return False
    return True

N = int(input())
for i in range(2, N+1):
    if isPrime(i):
        print(i, end=" ")