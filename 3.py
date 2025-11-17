n,m = map(int, input().split("x"))
k = int(input())
if (k % n == 0 or k % m == 0) and 1 <= k < n * m:
    print('успешно')
else:
    print('несущественно')
