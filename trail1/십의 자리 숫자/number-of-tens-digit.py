
count = [0] * 10

numbers = list(map(int, input().split()))

for num in numbers:
    if num == 0:
        break

    digit = (num // 10) % 10
    count[digit] += 1

for i in range(1, 10):
    print(f"{i} - {count[i]}")
