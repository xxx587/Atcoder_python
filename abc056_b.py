W, a, b = map(int, input().split())

temp = 0

if a > b:
    temp = b
    b = a
    a = temp

if a + W < b:
    print(b - (a + W))
else:
    print(0)
