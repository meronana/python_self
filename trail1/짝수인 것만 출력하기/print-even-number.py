n = int(input())
arr = list(map(int, input().split()))

for i in range(n):
    if int(arr[i])%2 == 0:
        print(arr[i],end=" ")
    else:
        continue

