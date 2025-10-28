days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']

print("All Days:", days)
print()

print("First day of the week:", days[0])
print("Last day of the week:", days[-1])
print("Middle day of the week:", days[len(days)//2])

print("First 3 days of the week:", days[:3])
print("Last 2 days of the week:", days[-2:])

print("\nDay list:")
for d in days:
    print(d)

# use print() or \n to make new line