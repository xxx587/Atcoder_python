number = list(map(int, input().split()))
number.sort(reverse=True)
if number == [7, 5, 5]:
    print("YES")
else:
    print("NO")
