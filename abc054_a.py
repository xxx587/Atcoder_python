A, B = map(int, input().split())

if A == B:
    print("Draw")
elif A == 1 or B == 1:
    if A > B:
        print("Bob")
    else:
        print("Alice")
elif A > B:
    print("Alice")
else:
    print("Bob")
