N = int(input())

print(N * 800 if N < 15 else N * 800 - 200 * int(N / 15))
