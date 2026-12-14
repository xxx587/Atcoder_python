import sys

N, L, *text = sys.stdin.read().split()
text.sort()
print("".join(text))
