Sa = input()
Sb = input()
Sc = input()

isTurn = "a"

while True:
    if isTurn == "a":
        if len(Sa) == 0:
            print("A")
            break
        else:
            isTurn = Sa[0]
            Sa = Sa[1:]
    elif isTurn == "b":
        if len(Sb) == 0:
            print("B")
            break
        else:
            isTurn = Sb[0]
            Sb = Sb[1:]
    else:
        if len(Sc) == 0:
            print("C")
            break
        else:
            isTurn = Sc[0]
            Sc = Sc[1:]
