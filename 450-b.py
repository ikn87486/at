n = int(input())
cost = []

for _ in range(n):
    cost.append([0] * n)

for i in range(n - 1):
    row = list(map(int, input().split()))

    for j in range(len(row)):
        cost[i][i + j + 1] = row[j]

for a in range(n):
    for b in range(a + 1, n):
        for c in range(b + 1, n):
            if cost[a][c] > cost[a][b] + cost[b][c]:
                print("Yes")
                exit()
print("No")