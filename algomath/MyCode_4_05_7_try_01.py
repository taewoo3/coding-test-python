N, M = map(int, input().split())
A = [None] * M
B = [None] * M
for i in range(M):
    A[i], B[i] = map(int, input())

G = [[] for _ in range(N)]
for i in range(N):
    G[A[i]].append(B[i])
    G[B[i]].append(A[i])

COLOR = [0] * N
CHECKED = [False] * N
for i in range(N):
    CHECKED[i] = True
// 포기