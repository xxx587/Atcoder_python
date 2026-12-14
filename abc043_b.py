text = input()
result = ""

for i in text:
    if i == "0":
        result += "0"
    elif i == "1":
        result += "1"
    else:
        result = result[:-1]

print(result)
