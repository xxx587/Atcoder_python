N, K = map(int, input().split())
D = list(map(int, input().split()))

number = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

while True:
    isHate = any(int(digit) in D for digit in str(N))
    if isHate == True:
        N += 1
    else:
        print(N)
        break
