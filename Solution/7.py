N = int(input())
textList = []

textCol = 10

for i in range(N):
    text = input()
    textList.append(text)
    
    if (len(text) > 10):
        textCol = len(text)

print(f"+-{"-" * textCol}-+-{"-" * textCol}-+--------+")
print(f"| {"Text":^{textCol}} | {"Reverse":^{textCol}} | {"Length":^6} |")
print(f"+-{"-" * textCol}-+-{"-" * textCol}-+--------+")

for i in textList:
    print(f"| {i:<{textCol}} | {i[::-1]:<{textCol}} | {len(i):^6} |")

print(f"+-{"-" * textCol}-+-{"-" * textCol}-+--------+")

# def printLine(x):
#     print(f"+-{"-" * x}-+-{"-" * x}-+--------+")