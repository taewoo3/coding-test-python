def GCD(A, B):
    while A >= 1 and B >= 1:
        if (A > B):
            A = A % B
        else:
            B = B % A
    if (A >= 1):
        return A
    else:
        return B
N = int(input())
A = list(map(int, input().split()))
answer = A[0] * A[1] // GCD(A[0], A[1])
for i in range(2, N):
    answer = answer * A[i] // GCD(answer, A[i])
print(answer)