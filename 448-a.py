n, x = map(int, input().split())
my_list = []

my_list = list(map(int, input().split()))

for i in range(n):
    if my_list[i] < x:
        x = my_list[i]
        print(1)
    else:
        print(0)

