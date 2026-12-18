N, M = map(int, input().split())
A = [input() for _ in range(N)]
B = [input() for _ in range(M)]

ans = "No"

for i in range(N - M + 1):
    for j in range(N - M + 1):
        p = True
        for k in range(M):
            for l in range(M):
                if A[i + k - 1][j + l - 1] != B[k][l]:
                    p = False
        if p:
            ans = "Yes"

print(ans)
