from itertools import count

n = int(input())
arr = [1, n]


for i in count(0, 1):
    while arr[-1] <= 100:
        arr.append(arr[-1] + arr[-2])
    else:
        break

print(*arr)
        
    