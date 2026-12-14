import sys

N, K, X, Y = map(int, sys.stdin.read().split())

result = 0

for i in range(min(N, K)):
    result += X

for j in range(N - K):
    result += Y

print(result)
