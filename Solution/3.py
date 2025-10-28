start = int(input("FROM: "))
end = int(input("TO: "))

sum_even = 0
sum_odd = 0

for i in range(start, end + 1):
    if i % 2 == 0:
        sum_even += i
    else:
        sum_odd += i

print("SUM ODD:", sum_odd)
print("SUM EVEN:", sum_even)
