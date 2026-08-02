N = int(input())
divisors = []
LIMIT = int(N ** 0.5)
for i in range(2, LIMIT + 1):
    while (N % i == 0):
        N /= i
        divisors.append(i)
if N >= 2:
	divisors.append(int(N))

print(*divisors)