arr = list(map(int, input().split()))
n = len(arr)

for i in range(n):
    if arr[i] == 0:
        break
    elif arr[i] % 2 == 0:
        print(int(arr[i]/2), end = " ")
    else:
        print(int(arr[i]+3), end = " ")
