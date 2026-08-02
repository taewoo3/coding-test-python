N = int(input())
divisors = []
while (N > 1):
    LIMIT = int(N ** 0.5)
    divided = False
    for i in range(2, LIMIT + 1):
        if (N % i) == 0:
            divided = True
            break
    if (not divided):
        i = N
    divisors.append(i)
    N //= i
    
# print(" x ".join(map(str, divisors)))
# print(map(str, divisors))
for i, d in enumerate(divisors):
    print(d, end="")
    if i < len(divisors) - 1:
        print(" x ", end="")
