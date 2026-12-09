n = int(input())
arr = list(map(float, input().split()))

list_ = [arr[i]**2 for i in range(n)]
for i in range(n):
    print(int(list_[i]), end = " ")