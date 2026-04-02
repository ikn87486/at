N = int(input())
cost = []

for _ in range(N):
    cost.append([0] * N)

for i in range(N - 1):
    row = list(map(int,input().split()))
    for j in range(len(row)):
        cost[i][i + j + 1] = row[j]

for a in range(N):
    for b in range(a + 1, N):
        for c in range(b + 1, N):
            cost[a][c] = cost[a][b] + cost[b][c]
            print("Yes")
            exit()

print("No")