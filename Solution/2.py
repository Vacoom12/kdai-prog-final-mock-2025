war1 = input()
power1 = float(input())
war2 = input()
power2 = float(input())

if (power1 > power2):
    print(f"{war1} win!")
    diff = power1 - power2
    print(f"{diff:.2f}")
elif (power1 < power2):
    print(f"{war2} win!")
    diff = power2 - power1
    print(f"{diff:.2f}")
else:
    print("Tie!")