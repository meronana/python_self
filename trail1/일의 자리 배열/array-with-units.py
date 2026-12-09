arr = list(map(int, input().split()))

for i in range(10):
    a = arr[i] + arr[i+1]
    arr.append(a)
    print(arr[i]%10,end=" ")
   