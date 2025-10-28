x = int(input())
n = int(input())

for i in range(1, n + 1):
    if i % x == 0:
        print(i, end=" ")