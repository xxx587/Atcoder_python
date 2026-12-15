N = int(input())
S = input().strip()

result = 0
answer = 0

for ch in S:
    if ch == "I":
        result += 1
    else:
        result -= 1
    answer = max(answer, result)

print(answer)
