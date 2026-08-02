N = int(input())
A = list(map(int, input().split()))
cnt_100 = 0
cnt_200 = 0
cnt_300 = 0
cnt_400 = 0
for i in range (0, N):
    if A[i] == 100:
        cnt_100 += 1
    elif A[i] == 200:
        cnt_200 += 1
    elif A[i] == 300:
        cnt_300 += 1
    elif A[i] == 400:
        cnt_400 += 1
print(cnt_100*cnt_400 + cnt_200*cnt_300)