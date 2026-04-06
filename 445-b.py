
n = int(input())
string = []
longest_list = 0

for i in range(n):
    string.append(input())

for i in range(n):
    longest_list = max(len(string[i]), longest_list)
# print(longest_list)

point = ""
added_string = ""
for i in range(n):
    point = ""
    diff = longest_list - len(string[i])
    add_point = diff // 2
    point += '.' * add_point
        
    added_string = (point + string[i] + point)

    print(added_string)