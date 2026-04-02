string = []
string = input()
count = 0

n = len(string)

for i in range(n):
    if string[i] == "i" or string[i] == "j":
        count += 1

print(count)