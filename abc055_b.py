N = int(input())

mod = pow(10, 9) + 7
start = 1

for i in range(1, N + 1):
    start = start * i % mod

print(start)
