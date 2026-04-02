n,m = map(int, input().split())

d = int(n / 2)

if n - d >= m:
    print("Yes")
else:
    print("No")