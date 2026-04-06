guest_num,drink_num = map(int, input().split())
n = guest_num
count = 0
list_hope = [0]
list_used = []

for i in range(n):
    k = int(input())
    list_hope = list(map(int, input().split()))
    decided_drink = 0

    for drink in list_hope:
        if drink not in list_used:
            decided_drink = drink
            list_used.append(drink)
            break

    print(decided_drink)