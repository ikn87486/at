string = []
string = input()
#print(string)

n = len(string)
#print(n)

if string[0] == string[n - 1]:
    print("Yes")
else:
    print("No")