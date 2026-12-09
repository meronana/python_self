arr = list(map(float, input().split()))
n = len(arr)

for i in range(n):
    if arr[i] %3 == 0:
        a = i
        break

print(int(arr[a-1]))