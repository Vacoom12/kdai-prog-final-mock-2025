def find_average(scores):
    return sum(scores) / len(scores)

def find_highest(scores):
    return max(scores)

def find_lowest(scores):
    return min(scores)

n = int(input())
scores = []

for i in range(n):
    scores.append(float(input()))

avg = find_average(scores)
highest = find_highest(scores)
lowest = find_lowest(scores)

print(f"Average score: {avg:.2f}")
print(f"Highest score: {highest:.2f}")
print(f"Lowest score: {lowest:.2f}")