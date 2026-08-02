n = int(input())
A = list(map(int, input().split()))

cnt_1 = 0
cnt_2 = 0
cnt_3 = 0
for i in range(0, n):
    if (A[i] == 1):
        cnt_1 += 1
    elif (A[i] == 2):
        cnt_2 += 1
    elif (A[i] == 3):
        cnt_3 += 1
print((cnt_1*(cnt_1-1) + cnt_2*(cnt_2-1) + cnt_3*(cnt_3-1))//2)