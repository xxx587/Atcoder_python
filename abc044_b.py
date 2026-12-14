text = input().strip()

for i in set(text):
    if text.count(i) % 2 != 0:
        print("No")
        break
else:
    print("Yes")
